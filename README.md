# ComfyUI PuLID Flux ll

用 PuLID 将参考人像的身份特征引入 FLUX。分别加载人脸分析和视觉编码组件，检测参考人脸后将身份条件应用到生成模型。

[节点索引](#catalog)　·　[示例工作流 ↗](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/078-pulid-options.json)　·　[打包说明](PACKAGING.md)　·　[许可协议](LICENSE)　·　[原版说明](#original)

## 使用示例

```mermaid
flowchart LR
    A["准备角色参考图"] --> B["加载人脸与视觉编码组件"] --> C["提取并应用身份特征"] --> D["采样生成新场景人像"]
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style C fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style D fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

## 安装与定位

接口参考版本 **1.2.1**　·　**8** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

在已配置对应 Registry 的 ComfyUI 环境中，使用以下命令安装指定版本。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-pulid-flux-ll-offline@1.2.1 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Apply PuLID Flux**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。蓝色表示必填项，橙色表示可选项，绿色表示输出。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Apply PuLID Flux](docs-cn/ports-01.md#node-1) | `ApplyPulidFlux` | 8 / 2 | `MODEL` |
| [Fix PuLID Flux Patch](docs-cn/ports-01.md#node-2) | `FixPulidFluxPatch` | 1 / 0 | `MODEL` |
| [Load Eva Clip (PuLID Flux)](docs-cn/ports-01.md#node-3) | `PulidFluxEvaClipLoader` | 0 / 0 | `EVA_CLIP` |
| [Load FaceNet (PuLID Flux)](docs-cn/ports-01.md#node-4) | `PulidFluxFaceNetLoader` | 1 / 0 | `FACEANALYSIS` |
| [Load InsightFace (PuLID Flux)](docs-cn/ports-01.md#node-5) | `PulidFluxInsightFaceLoader` | 1 / 0 | `FACEANALYSIS` |
| [Load PuLID Flux Model](docs-cn/ports-01.md#node-6) | `PulidFluxModelLoader` | 1 / 0 | `PULIDFLUX` |
| [Pulid Flux Face Detector](docs-cn/ports-01.md#node-7) | `PulidFluxFaceDetector` | 3 / 0 | `IMAGE` |
| [Pulid Flux Options](docs-cn/ports-01.md#node-8) | `PulidFluxOptions` | 3 / 0 | `OPTIONS` |

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-pulid-flux-ll-offline

Offline-ready, memory-guarded repackaging of [ComfyUI_PuLID_Flux_ll](https://github.com/lldacing/ComfyUI_PuLID_Flux_ll) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`2` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `5` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
