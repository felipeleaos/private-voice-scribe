# Notas de versão

## 0.0.1 (24/12/2026)

> **Versão 0.0.1, sempre em construção.** Segue mudando e melhorando; sugestões são bem-vindas.

Primeira publicação de Private Voice Scribe (PVS).

- large-v3, legendas e separação de quem fala (opcional).

Usa e cita: [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (SYSTRAN); [Whisper](https://github.com/openai/whisper) (modelo) (OpenAI); [WhisperX](https://github.com/m-bain/whisperX) (Max Bain e colaboradores). Sem afiliação nem apoio dos autores.

Skills próprias tratam conteúdo externo como dado. Sem dados pessoais, de candidatos ou de clientes.

### Instalar

No Claude Code, uma linha de cada vez:

```
/plugin marketplace add felipeleaos/pvs-private-voice-scribe
```

```
/plugin install pvs@pvs-private-voice-scribe
```

### Todas as skills ou só uma

O plugin traz 1 skill: `transcrever-audio`.
Para instalar só uma: `npx skills add felipeleaos/pvs-private-voice-scribe --skill transcrever-audio`, ou baixe o .zip dela nos arquivos desta versão.
Uma skill avulsa vem sem os hooks do plugin.
