# Como instalar o Private Voice Scribe (PVS)

Antes, veja [o que vem de terceiros e o que roda sozinho](README.pt-BR.md).

## Claude Code

```
/plugin marketplace add felipeleaos/pvs-private-voice-scribe
```

```
/plugin install pvs@pvs-private-voice-scribe
```

Pelo terminal: `claude plugin marketplace add felipeleaos/pvs-private-voice-scribe` e `claude plugin install pvs@pvs-private-voice-scribe`.
Atualizar: `claude plugin marketplace update pvs-private-voice-scribe` e `claude plugin update pvs@pvs-private-voice-scribe`.

## Claude no site, app e Cowork

**Customize > Plugins > Add marketplace**, cole `https://github.com/felipeleaos/pvs-private-voice-scribe` e instale.
Uma skill só: baixe o .zip na página de [releases](https://github.com/felipeleaos/pvs-private-voice-scribe/releases) e envie em
**Plugins > Add > Upload plugin** ou **Customize > Skills > Upload a skill**. Precisa de execução de código ligada.
Skills que usam programas do seu computador pedem Claude Code ou Cowork.

## OpenAI Codex

```
codex plugin marketplace add felipeleaos/pvs-private-voice-scribe
codex plugin add pvs@pvs-private-voice-scribe
```

## Gemini CLI, Cursor, GitHub Copilot e outros

```
npx skills add felipeleaos/pvs-private-voice-scribe -a gemini-cli -a cursor -a github-copilot
```

Sem Node: copie a pasta de cada skill para `~/.agents/skills/` (Gemini CLI e Codex), `~/.claude/skills/` (Claude)
ou `~/.copilot/skills/` (Copilot).

Skills: transcrever-audio.

## O que foi testado

Claude Code e Codex CLI, a partir de pasta local. Site e app do Claude, Gemini CLI, Cursor e Copilot seguem a
documentação e não foram executados.
