"""Gerador sequencial de decisões de produto (Python 3.9+, POSIX)."""
import argparse
import fcntl
import hashlib
import os
import json
from pathlib import Path
import re
import sys
import tempfile
import time
from urllib.request import Request, urlopen
from urllib.error import URLError

BASE = Path(__file__).resolve().parent
FIELDS = {"solicitacao": "solicitacao", "spec": "spec", "resumo_atualizado": "resumo"}
SCHEMA = {"type": "object", "additionalProperties": False, "required": list(FIELDS),
          "properties": {k: {"type": "string"} for k in FIELDS}}
OPTIONS = {"num_ctx": 4096, "num_predict": 1800, "temperature": 0.7, "seed": 42}


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def api(route, body=None):
    data = None if body is None else encode(body).encode()
    req = Request(os.getenv("OLLAMA_URL", "http://127.0.0.1:11434").rstrip("/") + "/api/" + route, data=data,
                  headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=300) as res:
        return json.load(res)


def identity(backend):
    if backend == "fake":
        return {"backend": "fake", "version": "1"}
    for model in api("tags")["models"]:
        if model["name"] == "qwen3:8b":
            return {"backend": backend, "version": api("version")["version"],
                    "model": model["name"], "digest": model["digest"],
                    "quantization": model.get("details", {}).get("quantization_level")}
    raise ValueError("Instale o modelo com ollama pull qwen3:8b")


def payload(prompt, n, summary, error=""):
    message = f"Rodada {n:03d}\nResumo anterior:\n{summary}"
    if error:
        message += "\nCorrija apenas o formato: " + error
    return {"model": "qwen3:8b", "stream": False, "think": False, "options": OPTIONS,
            "format": SCHEMA, "messages": [{"role": "system", "content": prompt},
                                          {"role": "user", "content": message}]}


def generate(backend, request, n):
    if backend == "ollama":
        return api("chat", request)
    result = {"solicitacao": f"Solicitação sintética {n}.",
              "spec": f"# SPEC-{n:03d}\nAdicionar REQ-{n:03d}-01: exibir o marcador {n} no piloto.",
              "resumo_atualizado": f"Resumo sintético da decisão {n}."}
    return {"message": {"content": encode(result)}, "done": True}


def validate(raw, n, spec_words):
    result = json.loads(raw)
    if not isinstance(result, dict) or set(result) != set(FIELDS):
        raise ValueError("Esperados exatamente os três campos do esquema")
    if any(not isinstance(v, str) or not v.strip() for v in result.values()):
        raise ValueError("Todos os campos precisam conter texto")
    spec = result["spec"]
    words = len(spec.split())
    if words > spec_words:
        raise ValueError(f"Spec com {words} palavras excede o limite de {spec_words}")
    if not re.search(rf"\bSPEC-{n:03d}\b", spec) or not re.search(rf"\bREQ-{n:03d}-01\b", spec):
        raise ValueError("Informe os IDs locais SPEC-NNN e REQ-NNN-01")
    if len(result["resumo_atualizado"]) > 1800:
        raise ValueError("Resumo excede 1800 caracteres")
    return result


def freeze(parent, name, files):
    with tempfile.TemporaryDirectory(dir=parent, prefix=".tmp-") as tmp:
        stage = Path(tmp) / "dados"
        stage.mkdir()
        for filename, data in files.items():
            path = stage / filename
            path.write_bytes(data)
            path.chmod(0o444)
        if (parent / name).exists():
            raise ValueError(f"Destino já existe: {name}")
        stage.rename(parent / name)


def execute(args):
    root = args.corrida
    root.mkdir(parents=True, exist_ok=True)
    with (root / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        run_locked(args, root)


def run_locked(args, root):
    seed = (BASE / "resumo-000.md").read_bytes()
    prompt = (BASE / "prompt-po.txt").read_text(encoding="utf-8").replace(
        "{max_palavras_spec}", str(args.max_palavras_spec)).encode()
    config = {"protocol": 2, "spec_max_words": args.max_palavras_spec, "generator_sha256": digest(Path(__file__).read_bytes()),
              "backend": identity(args.backend), "rounds": args.rodadas,
              "attempts_per_invocation": args.tentativas, "options": OPTIONS,
              "schema": SCHEMA, "think": False, "summary_chars": 1800,
              "seed_sha256": digest(seed), "prompt_sha256": digest(prompt)}
    inputs = {"manifesto.json": encode(config).encode(), "resumo-000.md": seed, "prompt-po.txt": prompt}
    fixed = root / "protocolo"
    if not fixed.exists():
        freeze(root, "protocolo", inputs)
    if any((fixed / k).read_bytes() != v for k, v in inputs.items()):
        raise ValueError("Configuração, gerador ou seed divergente. Use outra corrida.")
    rounds = root / "rodadas"
    rounds.mkdir(exist_ok=True)
    names = sorted(p.name for p in rounds.iterdir() if not p.name.startswith(".tmp-"))
    if names != [f"{i:03d}" for i in range(1, len(names)+1)] or len(names) > args.rodadas:
        raise ValueError("Sequência de rodadas inválida")
    summary = seed.decode()
    for name in names:
        folder = rounds / name
        checks = json.loads((folder / "hashes.json").read_bytes())
        expected = {f"{label}-{name}.md" for label in FIELDS.values()}
        if set(checks) != expected or any(digest((folder / k).read_bytes()) != v for k, v in checks.items()):
            raise ValueError(f"Falha de integridade na rodada {name}")
        summary = (folder / f"resumo-{name}.md").read_text(encoding="utf-8")
    for n in range(len(names)+1, args.rodadas+1):
        error = ""
        for attempt in range(1, args.tentativas+1):
            request = payload(prompt.decode(), n, summary, error)
            start = time.monotonic()
            event = {"round": n, "attempt": attempt, "timestamp": time.time(),
                     "input_sha256": digest(encode(request).encode())}
            try:
                response = generate(args.backend, request, n)
                raw = response["message"]["content"]
                event.update(output_sha256=digest(raw.encode()), input_tokens=response.get("prompt_eval_count"),
                             output_tokens=response.get("eval_count"))
                if response.get("done_reason") == "length":
                    raise ValueError("Saída truncada")
                result = validate(raw, n, args.max_palavras_spec)
            except (ValueError, KeyError, URLError, TimeoutError) as exc:
                error = str(exc) if isinstance(exc, ValueError) else ""
                event.update(status="falha", reason=str(exc))
            else:
                files = {f"{label}-{n:03d}.md": result[k].encode() for k, label in FIELDS.items()}
                files["hashes.json"] = encode({k: digest(v) for k, v in files.items()}).encode()
                freeze(rounds, f"{n:03d}", files)
                event["status"] = "aceita"
                summary = (rounds / f"{n:03d}" / f"resumo-{n:03d}.md").read_text(encoding="utf-8")
            finally:
                event["seconds"] = time.monotonic() - start
                with (root / "tentativas.ndjson").open("a", encoding="utf-8") as log:
                    log.write(json.dumps(event, ensure_ascii=False) + "\n")
            if event["status"] == "aceita":
                break
        else:
            raise ValueError(f"Pausa na rodada {n}. Consulte tentativas.ndjson e repita o comando.")
    print(f"{args.rodadas} rodadas aceitas em {root}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("corrida", type=Path)
    parser.add_argument("--rodadas", type=int, choices=range(1, 101), metavar="1..100", default=5)
    parser.add_argument("--backend", choices=["fake", "ollama"], default="ollama")
    parser.add_argument("--tentativas", type=int, default=3)
    parser.add_argument("--max-palavras-spec", type=int, default=200,
                        help="máximo de palavras por spec, incluindo Markdown (padrão: 200)")
    args = parser.parse_args()
    if args.max_palavras_spec < 1:
        parser.error("--max-palavras-spec precisa ser positivo")
    if args.tentativas < 1:
        parser.error("--tentativas precisa ser positivo")
    try:
        execute(args)
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(f"Erro: {exc}")
