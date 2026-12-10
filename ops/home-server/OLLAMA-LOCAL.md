# Native Ollama on Ferngrotto

This is the version-controlled reference for the owner-tested native Windows service. It is separate from the existing art ecosystem so loading the configuration cannot restart ComfyUI or the relay. Do not add another Ollama process to the main ecosystem or start the WSL service.

## Existing host

The owner verified Ollama 0.24.0, `D:/ollama/ollama.exe serve`, PM2 name `kr-ollama`, private port 11434 and the copied model store on D:. The exact reference environment and arguments are in `ollama.ecosystem.config.json`. No reinstall or model download is needed. See [baseline receipts](../../projects/text-generation/FERNGROTTO-BASELINE.md) for prior controlled inference and unload evidence.

The read-only check below reports the native executable, matching PM2/port ownership, loopback-only listeners, model directory presence and counts of installed/loaded models. It does not prove the running environment points to the model directory; that was separately verified in the owner migration receipt. It never loads a model, queries the process environment, or prints credentials.

From a current Conductor checkout on Ferngrotto:

```powershell
& 'D:\code\Conductor\ops\home-server\Test-OllamaLocal.ps1'
```

An idle model count of zero is expected. A nonzero count is not permission to unload an active request. Do not run new inference until the art baseline and exclusive GPU maintenance conditions are verified.

## Restore only if the native service is missing

Use this procedure only in an authorized host maintenance window. Do not run it on the existing healthy process.

1. Confirm the native executable is already installed at D:/ollama/ollama.exe and the local model store exists. For a new host, install the approved Windows build to D:/ollama and create D:/ollama/models; preserve existing models, and verify the exact executable version. Do not install into WSL or fetch models automatically.
2. Confirm no other process owns port 11434. If a listener exists, identify its ownership and stop the procedure rather than killing it. If WSL Ollama is installed, ensure it remains inactive and disabled before proceeding.
3. If PM2 already has kr-ollama, inspect its status and stop this procedure. Do not create a duplicate, overwrite a working configuration or restart unrelated services.
4. Start the standalone reference config only when the service is absent and the port is free:

```powershell
pm2 start 'D:\code\Conductor\ops\home-server\ollama.ecosystem.config.json'
```

5. Run the read-only check and verify process stability, then save the PM2 process list. Do not save an errored process. The existing host has already saved the working list; reboot persistence has not been independently verified.

The explicit `serve` argument avoids the interactive Windows launcher under PM2; one request/model, 4096 context and zero default keep-alive match the tested setup. The server is not an authorization boundary for competing GPU consumers. Future scheduler work will own arbitration. Do not expose the endpoint remotely, add paid fallbacks, install experimental dependencies in live ComfyUI, or run uncoordinated benchmarks.

## Rollback

Only if this procedure created a new unhealthy kr-ollama process, stop/remove that PM2 entry after confirming its identity and no in-flight work; leave model files intact. Do not touch the existing art services, WSL model directories or network shares. A port collision requires diagnosis, not broad process termination.
