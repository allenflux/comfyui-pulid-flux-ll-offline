# Packaging & Hardening Summary — `comfyui-pulid-flux-ll-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-pulid-flux-ll-offline` |
| Version | `1.1.5` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/lldacing/ComfyUI_PuLID_Flux_ll` (`unknown`) |
| Python Files Modified | `4` / `23` |
| OOM Preflight Call Sites Guarded | `2` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `5` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `0` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `1` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |
