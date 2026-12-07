"""Execute com python3 -m unittest -v."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import simulador


class SimuladorCLI(unittest.TestCase):
    def executar(self, pasta, rodadas, *opcoes):
        return subprocess.run(
            [sys.executable, str(Path(__file__).with_name("simulador.py")),
             str(pasta), "--backend", "fake", "--rodadas", str(rodadas), *opcoes],
            capture_output=True, text=True,
        )

    def test_corridas_e_retomada(self):
        with tempfile.TemporaryDirectory() as tmp:
            for n in (5, 100):
                pasta = Path(tmp) / str(n)
                self.assertEqual(self.executar(pasta, n).returncode, 0)
                self.assertEqual(len(list(pasta.glob("rodadas/*/spec-*.md"))), n)
                log = pasta / "tentativas.ndjson"
                original = log.read_bytes()
                self.assertEqual(self.executar(pasta, n).returncode, 0)
                self.assertEqual(log.read_bytes(), original)
                self.assertNotEqual(self.executar(pasta, n, "--max-palavras-spec", "201").returncode, 0)
                if n == 100:
                    resumo_100 = (pasta / "rodadas/100/resumo-100.md").read_text()
                    self.assertIn("SPEC-001:", resumo_100)
                    self.assertIn("SPEC-100:", resumo_100)

    def test_spec_longa(self):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            resultado = self.executar(pasta, 1, "--max-palavras-spec", "5")
            self.assertNotEqual(resultado.returncode, 0)
            eventos = [json.loads(s) for s in (pasta / "tentativas.ndjson").read_text().splitlines()]
            self.assertEqual(len(eventos), 3)
            for evento in eventos:
                self.assertEqual(evento["status"], "falha")
                self.assertIn("limite de 5", evento["reason"])
            self.assertFalse(list((pasta / "rodadas").iterdir()))

    def test_validate_resumo_rodada(self):
        prev = "## Alterações já especificadas\n- SPEC-001: expiração de sessão ociosa.\n"
        base_payload = {
            "solicitacao": "Adicionar revogação imediata.",
            "spec": "# SPEC-002\nREQ-002-01: revogar sessões comprometidas.",
        }
        multilinha = json.dumps({**base_payload, "resumo_rodada": "SPEC-002: linha 1\nlinha 2"})
        with self.assertRaisesRegex(ValueError, "única linha"):
            simulador.validate(multilinha, 2, 200, prev)

        longo = json.dumps({**base_payload, "resumo_rodada": "SPEC-002: " + "x" * simulador.SUMMARY_LINE_CHARS})
        with self.assertRaisesRegex(ValueError, rf"{simulador.SUMMARY_LINE_CHARS}.*SPEC-002"):
            simulador.validate(longo, 2, 200, prev)

        sem_spec = json.dumps({**base_payload, "resumo_rodada": "revogação imediata de sessões."})
        with self.assertRaisesRegex(ValueError, "SPEC-002"):
            simulador.validate(sem_spec, 2, 200, prev)

        duplicado = json.dumps({**base_payload, "resumo_rodada": "SPEC-002: Expiração de sessão ociosa."})
        with self.assertRaisesRegex(ValueError, "Funcionalidade repetida"):
            simulador.validate(duplicado, 2, 200, prev)

        prev_parafrase = "## Alterações já especificadas\n- SPEC-001: Auditoria de sessões com registro de eventos críticos e IP.\n"
        quase_duplicado = json.dumps({**base_payload, "resumo_rodada": "SPEC-002: Registro de auditoria com eventos críticos e endereço IP."})
        with self.assertRaisesRegex(ValueError, "Funcionalidade repetida"):
            simulador.validate(quase_duplicado, 2, 200, prev_parafrase)

        valido = json.dumps({**base_payload, "resumo_rodada": "- SPEC-002: revogação imediata de sessões comprometidas."})
        res = simulador.validate(valido, 2, 200, prev_parafrase)
        self.assertIn("SPEC-002", res["resumo_rodada"])

    def test_append_summary_e_payload(self):
        seed = "Base V000.\n"
        r1 = simulador.append_summary(seed, "- SPEC-001: expiração de sessão.")
        self.assertEqual(r1.count(simulador.HISTORY_HEADER), 1)
        self.assertIn("\n- SPEC-001: expiração de sessão.\n", r1)

        r2 = simulador.append_summary(r1, "SPEC-002: revogação global.")
        self.assertEqual(r2.count(simulador.HISTORY_HEADER), 1)
        self.assertIn("\n- SPEC-001: expiração de sessão.\n- SPEC-002: revogação global.\n", r2)

        p1_a1 = simulador.payload("prompt", 1, seed, attempt=1)
        p1_a2 = simulador.payload("prompt", 1, seed, attempt=2)
        p2_a1 = simulador.payload("prompt", 2, r1, attempt=1)
        seeds = {p1_a1["options"]["seed"], p1_a2["options"]["seed"], p2_a1["options"]["seed"]}
        self.assertEqual(len(seeds), 3)
        self.assertIn("SPEC-002", p2_a1["messages"][1]["content"])
        self.assertIn(simulador.AREAS[0], p1_a1["messages"][1]["content"])
        self.assertIn(simulador.AREAS[1], p1_a2["messages"][1]["content"])
        self.assertIn(simulador.AREAS[1], p2_a1["messages"][1]["content"])

    def test_prior_attempts(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "tentativas.ndjson"
            self.assertEqual(simulador.prior_attempts(log, 9), 0)
            log.write_text(
                "\n".join([
                    json.dumps({"round": 8, "attempt": 1, "status": "aceita"}),
                    json.dumps({"round": 9, "attempt": 1, "status": "falha"}),
                    "linha-invalida",
                    json.dumps({"round": 9, "attempt": 2, "status": "falha"}),
                    json.dumps({"round": 9, "attempt": 3, "status": "falha"}),
                ]) + "\n",
                encoding="utf-8",
            )
            offset = simulador.prior_attempts(log, 9)
            self.assertEqual(offset, 3)
            self.assertEqual(simulador.prior_attempts(log, 10), 0)
            s_inicial = simulador.payload("p", 9, "r", attempt=1)["options"]["seed"]
            s_retomada = simulador.payload("p", 9, "r", attempt=offset + 1)["options"]["seed"]
            self.assertNotEqual(s_inicial, s_retomada)
