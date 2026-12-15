# PuLID Flux ll

简体中文 · [English](README.en.md)

## 简介

用 PuLID 将参考人像的身份特征引入 FLUX。

**主要功能**

- 独立加载人脸分析模型与 EVA-CLIP 编码器
- 用 `weight` 调整参考人脸的身份引导强度
- 可用注意力遮罩和采样区间限定生效范围

<details>
<summary>常用参数的可选值</summary>

- [Load InsightFace (PuLID Flux)](docs-cn/ports-01.md#node-5) · `provider`  
  `CPU` · `CUDA` · `ROCM`

</details>

<a name="catalog"></a>

[查看全部 8 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>用参考人像生成新场景</summary>

先加载人脸分析和视觉编码组件，确认参考图中的人物能被检测到。把提取的身份特征接入模型后，便可用提示词描述新的场景和构图。

相关节点　[Load PuLID Flux Model](docs-cn/ports-01.md#node-6) · [Load InsightFace (PuLID Flux)](docs-cn/ports-01.md#node-5) · [Load Eva Clip (PuLID Flux)](docs-cn/ports-01.md#node-3) · [Apply PuLID Flux](docs-cn/ports-01.md#node-1)

![用参考人像生成新场景](docs-cn/art/workflow.svg)

![Load PuLID Flux Model 接线图](docs-cn/art/node-006.svg)

</details>

<details>
<summary>设置人脸排序规则</summary>

配置从右到左的人脸顺序，指定索引 `0` 和对齐模式 `1`。

示例节点　[Pulid Flux Options](docs-cn/ports-01.md#node-8)

![设置人脸排序规则](docs-cn/art/node-008.svg)

</details>

## ComfyUI 工作流

[设置人脸排序规则 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/078-pulid-options.json)

预览文本应包含 `right-left`。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-pulid-flux-ll-offline@1.2.1 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Apply PuLID Flux`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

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
