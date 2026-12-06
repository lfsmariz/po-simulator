"""Execute com python3 -m unittest -v."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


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
