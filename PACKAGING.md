# comfyui-pulid-flux-ll-offline 1.2.1

基于 1.2.0 版本的离线包，源包 SHA-256 为 `f3f26e08f2a9c7d0559a8176fa6a62ce1129340f6ae1ceaa150e61655f17f4d4`。保留节点 ID、工作流参数、依赖与许可证。使用 Linux x86_64、CPython 3.12 和 ComfyUI 0.48.1，安装选项 `--mode local --no-deps --exit-on-fail`。

## 内存预检

按类型提升和输出缓冲区宽度估算 cat 和 stack，按填充值推断 full 的默认类型。repeat_interleave 按实际重复总量和每项元素数计算。沿用原来 64 MiB 的预检门槛和 ComfyUI 的内存检查接口。预检针对输出张量，不涵盖所有算子的内部临时空间。

补丁在 2.5 GiB 无网络 CPU 容器通过类型、输出尺寸、拒绝与恢复回归。每个适用模块覆盖 9 个生产阈值边界，超预算场景用拦截后端验证。GPU 异步路径只做接口检查。最终 ZIP 的 SHA-256、单包断网启动、注册核验与签名状态见按版本配套的外部发布记录。未单独承诺所有业务模型推理均通过。

## 上一版打包记录

## Dev Registry 1.1.9

原节点 ID 和端口保留。按需导入推理依赖，先核对本地模型再加载。provider 需要 insightface、对应 ONNX Runtime 和 models/insightface/models/antelopev2 的检测及识别模型。eva_clip 使用 models/text_encoders 或 models/clip 下的 EVA02_CLIP_L_336_psz14_s6B.pt 或已有 HF 缓存，使用受限张量读取。pulid_file 从 models/pulid 选择。facexlib 检测与解析权重放在 models/facexlib。备用 FaceNet 需匹配的 facenet-pytorch 与本地 models/facenet/20180402-114759-vggface2.pt。未打包第三方权重，实际人脸推理待具备对应运行依赖和授权权重后测。

Linux amd64 断网 2.5 GiB CPU 单包注册与接口检查。GPU 推理、完整工作流和压力测试待验收。

# Packaging & Hardening Summary — `comfyui-pulid-flux-ll-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-pulid-flux-ll-offline` |
| Version | `1.1.6` |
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

## 本轮复核（2026-12-12）

- Hugging Face 本地模型缺失时提示配置路径、文件、缓存与修复步骤，保留原异常类型。
- ZIP 候选版本为 `1.1.6`。此候选包尚缺目标镜像生成的节点清单。完整工作流、GPU 和 OOM 验收等待实测。


## Dev Registry 候选版 1.1.7

由 `comfyui-pulid-flux-ll-offline-1.1.6.zip`（SHA-256 `3f40ca9484bd63270256e2138ba22444a90bec18d51f0e9afcf396519017c12b`）重打包。发布者为 `allenflux`，保留原始运行时代码、资产与许可声明。此版先暂存于 Registry，实际工作流与索引在统一复验后更新。

## Security Hardening (1.2.2, 2026-12-26)

- Replaced unbounded `urllib.request.urlopen` in `eva_clip/pretrained.py` with bounded atomic download (30s socket / 600s wall-clock / 4 GiB cap).
