"""Transcreve audio e video no proprio computador com faster-whisper.

Uso: python transcrever.py <arquivo ou pasta> [--idioma pt] [--legenda] [--termos "nomes, siglas"]
"""

import argparse
import sys
from pathlib import Path

EXTENSOES = {".opus", ".ogg", ".mp3", ".m4a", ".mp4", ".wav", ".webm", ".flac", ".aac", ".mkv", ".mov"}
BAIXA_CONFIANCA = -1.0  # avg_logprob abaixo disso: trecho marcado com [?]


def fmt(t):
    m, s = divmod(int(t), 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def fmt_srt(t):
    return f"{fmt(t)},{int(t * 1000) % 1000:03d}"


def carregar(nome, dispositivo):
    """Usa a placa de video NVIDIA quando houver; senao, o processador."""
    from faster_whisper import WhisperModel
    import ctranslate2

    if dispositivo == "auto":
        dispositivo = "cuda" if ctranslate2.get_cuda_device_count() > 0 else "cpu"
    tipo = "float16" if dispositivo == "cuda" else "int8"
    return WhisperModel(nome, device=dispositivo, compute_type=tipo), dispositivo


def transcrever(modelo, arq, a):
    segs, info = modelo.transcribe(
        str(arq),
        language=None if a.idioma == "auto" else a.idioma,
        task="translate" if a.traduzir else "transcribe",
        vad_filter=True,
        beam_size=5,
        initial_prompt=a.termos,
    )
    return list(segs), info


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("entrada")
    p.add_argument("--modelo", default="large-v3", help="large-v3 (padrao), large-v3-turbo, medium, small...")
    p.add_argument("--idioma", default="auto", type=str.lower, help="auto, pt, en, es, fr, de, it, ...")
    p.add_argument("--dispositivo", default="auto", choices=["auto", "cpu", "cuda"])
    p.add_argument("--traduzir", action="store_true", help="traduz para ingles")
    p.add_argument("--legenda", action="store_true", help="grava tambem um .srt")
    p.add_argument("--termos", help="nomes, siglas e jargoes que aparecem no audio")
    p.add_argument("--saida", help="pasta dos arquivos (padrao: ao lado do audio)")
    p.add_argument("--refazer", action="store_true", help="sobrescreve transcricao existente")
    a = p.parse_args(argv)

    alvo = Path(a.entrada)
    if not alvo.exists():
        sys.exit(f"Nao encontrei {alvo}")
    arquivos = [alvo] if alvo.is_file() else sorted(f for f in alvo.iterdir() if f.suffix.lower() in EXTENSOES)
    if not arquivos:
        sys.exit("Nenhum audio encontrado.")

    fila = []
    for arq in arquivos:
        base = (Path(a.saida) if a.saida else arq.parent) / arq.name
        txt, srt = Path(f"{base}.txt"), Path(f"{base}.srt")
        falta = not txt.exists() or (a.legenda and not srt.exists())
        if falta or a.refazer:
            fila.append((arq, txt, srt))
        else:
            print(f"PULADO (ja transcrito): {txt}")
    if not fila:
        return
    if a.saida:
        Path(a.saida).mkdir(parents=True, exist_ok=True)

    modelo, dispositivo = carregar(a.modelo, a.dispositivo)
    erros = 0
    for arq, txt, srt in fila:
        try:
            try:
                segs, info = transcrever(modelo, arq, a)
            except RuntimeError as e:  # ex.: bibliotecas CUDA ausentes
                if dispositivo != "cuda" or a.dispositivo == "cuda":
                    raise
                print(f"Placa de video falhou ({e}); seguindo no processador.")
                modelo, dispositivo = carregar(a.modelo, "cpu")
                segs, info = transcrever(modelo, arq, a)
        except Exception as e:  # um arquivo ruim nao para a pasta
            print(f"ERRO: {arq}: {e}")
            erros += 1
            continue
        linhas = [
            f"# Idioma: {info.language} (confianca {info.language_probability:.0%}) | modelo: {a.modelo} | [?] = conferir no audio"
        ]
        linhas += [
            f"[{fmt(s.start)}] {'[?] ' if s.avg_logprob < BAIXA_CONFIANCA else ''}{s.text.strip()}" for s in segs
        ]
        txt.write_text("\n".join(linhas) + "\n", encoding="utf-8")
        if a.legenda:
            srt.write_text(
                "".join(
                    f"{n}\n{fmt_srt(s.start)} --> {fmt_srt(s.end)}\n{s.text.strip()}\n\n" for n, s in enumerate(segs, 1)
                ),
                encoding="utf-8",
            )
        print(f"OK: {txt} | idioma: {info.language} | {dispositivo}")
    if erros:
        sys.exit(1)


if __name__ == "__main__":
    main()
