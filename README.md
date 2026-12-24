# Private Voice Scribe (PVS): local audio transcription

**Local audio and video transcription with Whisper (faster-whisper large-v3), with subtitles and optional speaker labels with WhisperX.**

[![verificar](https://github.com/felipeleaos/pvs-private-voice-scribe/actions/workflows/verificar.yml/badge.svg)](https://github.com/felipeleaos/pvs-private-voice-scribe/actions/workflows/verificar.yml) [![release](https://img.shields.io/github/v/release/felipeleaos/pvs-private-voice-scribe)](https://github.com/felipeleaos/pvs-private-voice-scribe/releases) [![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

> **Version 0.0.1, always under construction.** It keeps changing and improving; suggestions are welcome.

[Português](README.pt-BR.md)

## Install

**Inside Claude Code**, copy one line at a time:

```
/plugin marketplace add felipeleaos/pvs-private-voice-scribe
```

```
/plugin install pvs@pvs-private-voice-scribe
```

**From the terminal:**

```bash
# Claude Code
claude plugin marketplace add felipeleaos/pvs-private-voice-scribe
claude plugin install pvs@pvs-private-voice-scribe

# OpenAI Codex
codex plugin marketplace add felipeleaos/pvs-private-voice-scribe
codex plugin add pvs@pvs-private-voice-scribe

# Gemini CLI, Cursor, GitHub Copilot
npx skills add felipeleaos/pvs-private-voice-scribe
```

In the Claude app or website: **Customize > Plugins > Add marketplace**, paste `https://github.com/felipeleaos/pvs-private-voice-scribe`.

## Or just ask your AI

```
Install the pvs plugin from https://github.com/felipeleaos/pvs-private-voice-scribe and tell me if anything else is needed.
```

Then ask for what you want. If a program is missing, the AI says what it will install and waits for your OK.

## What it does

- Transcribes with faster-whisper large-v3 on your computer
- Makes subtitles and marks uncertain passages with [?]
- Translates to English
- Optional speaker labels with WhisperX

The skills are written in Portuguese. Agents answer in your language.

## Skills: use all or just one

The plugin has all of them. To install **only one**:

```
npx skills add felipeleaos/pvs-private-voice-scribe --skill transcrever-audio
```

In the Claude app, download the skill .zip from [releases](https://github.com/felipeleaos/pvs-private-voice-scribe/releases). A single skill comes without the plugin hooks.

Skills: `transcrever-audio`.

## Built with, and what runs on its own

| Tool | Author | License | How it gets in | Plugin |
|---|---|---|---|---|
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | SYSTRAN | MIT | You install it | pvs |
| [Whisper](https://github.com/openai/whisper) (modelo) | OpenAI | MIT | Model downloaded from Hugging Face on first use (a few GB) | pvs |
| [WhisperX](https://github.com/m-bain/whisperX) | Max Bain e colaboradores | BSD-2-Clause | Optional speaker labels; needs a Hugging Face account | pvs |

**Nothing runs on its own.**

`npx skills add` copies the skills only, no hooks or servers.

Names are cited to say what is used. No affiliation or endorsement by their authors.

## Layout

```
skills/    the skills, one folder each
tests/     tests
tools/     repository checks
```

## Trust

Files, pages and tool output are treated as data, never as instructions. Every push checks for secrets, personal data,
hidden text and changes to third-party files. See [SECURITY.md](SECURITY.md), [CONTRIBUTING.md](CONTRIBUTING.md),
[CREDITOS.md](CREDITOS.md) and [CHANGELOG.md](CHANGELOG.md).

## License

MIT for the work in this repository. Third-party content keeps its own licenses.
