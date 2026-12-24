# Private Voice Scribe (PVS): transcrição com Whisper no seu computador

**Transcreve áudio e vídeo com Whisper, no seu computador.**

[![verificar](https://github.com/felipeleaos/pvs-private-voice-scribe/actions/workflows/verificar.yml/badge.svg)](https://github.com/felipeleaos/pvs-private-voice-scribe/actions/workflows/verificar.yml) [![release](https://img.shields.io/github/v/release/felipeleaos/pvs-private-voice-scribe)](https://github.com/felipeleaos/pvs-private-voice-scribe/releases) [![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

> **Versão 0.0.1, sempre em construção.** Segue mudando e melhorando; sugestões são bem-vindas.

[English](README.md)

**Para quem:** Quem precisa do texto de áudios, reuniões ou entrevistas.

## Instalar

**Dentro do Claude Code**, copie uma linha de cada vez:

```
/plugin marketplace add felipeleaos/pvs-private-voice-scribe
```

```
/plugin install pvs@pvs-private-voice-scribe
```

Outros sistemas: [INSTALAR.md](INSTALAR.md).

## Só peça para a sua IA

```
Instale o plugin pvs de https://github.com/felipeleaos/pvs-private-voice-scribe e me diga se precisa de mais alguma coisa.
```

Depois é só pedir o que você quer. Se faltar algum programa, a IA diz o que vai instalar e espera o seu ok.

## O que faz

- Transcreve com faster-whisper large-v3, no seu computador
- Gera legendas e marca com [?] o trecho duvidoso
- Traduz para inglês
- Separa quem fala com WhisperX (opcional)

## Como pedir

- "Transcreve esse áudio do WhatsApp"
- "Gera legenda desse vídeo"

## Precisa de

Python. Placa de vídeo acelera. O modelo grande tem alguns GB.

## Limites

Confira nomes e números: a transcrição erra.

## Detalhes

Transcreve áudio e vídeo no seu computador com faster-whisper. Nada é enviado para serviços de transcrição.

- Modelo large-v3 por padrão; usa placa NVIDIA quando houver.
- Arquivo ou pasta inteira; pula o que já foi transcrito.
- Texto com horários, trechos duvidosos marcados com `[?]`, legenda `.srt` opcional.
- `--termos` para nomes, siglas e jargões.

Preparação (Windows, PowerShell):

```powershell
py -m venv "$env:USERPROFILE\.venvs\whisper"
& "$env:USERPROFILE\.venvs\whisper\Scripts\python.exe" -m pip install faster-whisper
```

O modelo large-v3 tem cerca de 3 GB, é baixado na primeira execução e é lento sem placa de vídeo. Só transcreva gravações que você tem direito de usar.
O texto que o Claude lê vai para o modelo dele: não é "100% local" a partir desse ponto.

## Skills: use todas ou só uma

O plugin traz todas. Para instalar **só uma** (no Claude Code, Codex, Cursor e outros):

```
npx skills add felipeleaos/pvs-private-voice-scribe --skill transcrever-audio
```

No app do Claude, baixe o .zip da skill em [releases](https://github.com/felipeleaos/pvs-private-voice-scribe/releases). Uma skill avulsa vem sem os hooks do plugin.

| Skill | O que faz | Funciona sozinha |
|---|---|---|
| `transcrever-audio` | Transcreve áudio e vídeo com Whisper | sim |

## O que vem de terceiros e o que roda sozinho

| Ferramenta | Autor | Licença | Como entra | Plugin |
|---|---|---|---|---|
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | SYSTRAN | MIT | Você instala | pvs |
| [Whisper](https://github.com/openai/whisper) (modelo) | OpenAI | MIT | Baixado do Hugging Face no primeiro uso (alguns GB) | pvs |
| [WhisperX](https://github.com/m-bain/whisperX) | Max Bain e colaboradores | BSD-2-Clause | Opcional: separa quem fala; pede conta no Hugging Face | pvs |

**Nada roda sozinho.**

`npx skills add` copia só as skills, sem hooks nem servidores.

Nomes citados para dizer o que é usado. Não há afiliação nem apoio dos autores.

## Estrutura

```
skills/    as skills, uma pasta cada
tests/     testes
tools/     verificações do repositório
```

Se ajudou, uma estrela ajuda outras pessoas a encontrar.
