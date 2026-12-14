<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="PuLID Flux ll · 用参考人脸保留新场景中的人物特征"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/078-pulid-options.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

用 PuLID 将参考人像的身份特征引入 FLUX。分别加载人脸分析和视觉编码组件，检测参考人脸后将身份条件应用到生成模型。

## 使用示例

![准备角色参考图 → 加载人脸与视觉编码组件 → 提取并应用身份特征 → 采样生成新场景人像](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.2.1**　·　**8** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-pulid-flux-ll-offline@1.2.1 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Apply PuLID Flux**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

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

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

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
