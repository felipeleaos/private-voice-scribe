# Pasta temporária com limpeza (opcional, Windows)

Para áudios que não precisam ficar guardados. Os comandos são para o próprio usuário rodar; o agente não
cria tarefa nem apaga arquivo.

Criar a pasta:

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\Transcricoes_Temp"
```

Apagar, todo dia, o que tiver mais de 45 dias **só dentro dessa pasta**:

```powershell
$acao = New-ScheduledTaskAction -Execute "powershell.exe" -Argument '-NoProfile -WindowStyle Hidden -Command "Get-ChildItem -LiteralPath $env:USERPROFILE\Transcricoes_Temp -Recurse -File | Where-Object LastWriteTime -lt (Get-Date).AddDays(-45) | Remove-Item -Force"'
Register-ScheduledTask -TaskName "Limpeza Transcricoes_Temp 45d" -Action $acao -Trigger (New-ScheduledTaskTrigger -Daily -At 12:00) -Settings (New-ScheduledTaskSettingsSet -StartWhenAvailable)
```

Trabalhe sempre com uma cópia do áudio. O que for para guardar, mova para outra pasta.
