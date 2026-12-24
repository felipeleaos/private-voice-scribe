"""Testa a logica sem baixar modelo: python -m unittest discover tests"""

import pathlib
import sys
import tempfile
import types
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "skills" / "transcrever-audio" / "scripts"))
import transcrever

CRIADOS = []


class Falso:
    def __init__(self, nome, device, compute_type):
        CRIADOS.append((nome, device, compute_type))
        self.device = device

    def transcribe(self, caminho, **kw):
        if self.device == "cuda":
            raise RuntimeError("cublas ausente")
        if "ruim" in caminho:
            raise ValueError("arquivo corrompido")

        def s(a, b, t, p):
            return types.SimpleNamespace(start=a, end=b, text=t, avg_logprob=p)

        info = types.SimpleNamespace(language="pt", language_probability=0.99)
        return iter([s(0, 1.5, " claro ", -0.2), s(3661.25, 3662, " duvidoso ", -1.4)]), info


class Fluxo(unittest.TestCase):
    def setUp(self):
        CRIADOS.clear()
        sys.modules["faster_whisper"] = types.SimpleNamespace(WhisperModel=Falso)
        sys.modules["ctranslate2"] = types.SimpleNamespace(get_cuda_device_count=lambda: 1)
        self.d = pathlib.Path(tempfile.mkdtemp())
        (self.d / "a.opus").write_bytes(b"x")

    def test_texto_legenda_e_volta_para_cpu(self):
        transcrever.main([str(self.d), "--legenda", "--saida", str(self.d / "out")])
        txt = (self.d / "out" / "a.opus.txt").read_text(encoding="utf-8")
        self.assertIn("[00:00:00] claro", txt)
        self.assertIn("[01:01:01] [?] duvidoso", txt)
        self.assertIn("01:01:01,250 --> 01:01:02,000", (self.d / "out" / "a.opus.srt").read_text(encoding="utf-8"))
        self.assertEqual([c[:2] for c in CRIADOS], [("large-v3", "cuda"), ("large-v3", "cpu")])

    def test_nao_sobrescreve(self):
        (self.d / "a.opus.txt").write_text("meu", encoding="utf-8")
        transcrever.main([str(self.d)])
        self.assertEqual((self.d / "a.opus.txt").read_text(encoding="utf-8"), "meu")
        self.assertEqual(CRIADOS, [])

    def test_arquivo_ruim_nao_para_os_outros(self):
        (self.d / "b_ruim.opus").write_bytes(b"x")
        (self.d / "c.opus").write_bytes(b"x")
        with self.assertRaises(SystemExit):
            transcrever.main([str(self.d), "--dispositivo", "cpu"])
        self.assertTrue((self.d / "c.opus.txt").exists())


if __name__ == "__main__":
    unittest.main()
