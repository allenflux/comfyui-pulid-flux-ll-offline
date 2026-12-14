# PuLID Flux ll · 接线图册

[返回节点索引](../README.md#catalog)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Apply PuLID Flux](#node-1) | `ApplyPulidFlux` | 8 / 2 | `MODEL` |
| [Fix PuLID Flux Patch](#node-2) | `FixPulidFluxPatch` | 1 / 0 | `MODEL` |
| [Load Eva Clip (PuLID Flux)](#node-3) | `PulidFluxEvaClipLoader` | 0 / 0 | `EVA_CLIP` |
| [Load FaceNet (PuLID Flux)](#node-4) | `PulidFluxFaceNetLoader` | 1 / 0 | `FACEANALYSIS` |
| [Load InsightFace (PuLID Flux)](#node-5) | `PulidFluxInsightFaceLoader` | 1 / 0 | `FACEANALYSIS` |
| [Load PuLID Flux Model](#node-6) | `PulidFluxModelLoader` | 1 / 0 | `PULIDFLUX` |
| [Pulid Flux Face Detector](#node-7) | `PulidFluxFaceDetector` | 3 / 0 | `IMAGE` |
| [Pulid Flux Options](#node-8) | `PulidFluxOptions` | 3 / 0 | `OPTIONS` |

<a name="node-1"></a>

### Apply PuLID Flux

工作流标识 `ApplyPulidFlux`　·　菜单 `pulid`

![Apply PuLID Flux · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `pulid_flux` | `PULIDFLUX` | — |
| 必填 | `eva_clip` | `EVA_CLIP` | — |
| 必填 | `face_analysis` | `FACEANALYSIS` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `weight` | `FLOAT` | -1.0 ～ 5.0 |
| 必填 | `start_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_at` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `attn_mask` | `MASK` | 遮罩 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-2"></a>

### Fix PuLID Flux Patch

工作流标识 `FixPulidFluxPatch`　·　菜单 `pulid`

![Fix PuLID Flux Patch · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-3"></a>

### Load Eva Clip (PuLID Flux)

工作流标识 `PulidFluxEvaClipLoader`　·　菜单 `pulid`

![Load Eva Clip (PuLID Flux) · 接线图](art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `EVA_CLIP` | `EVA_CLIP` | — |

<a name="node-4"></a>

### Load FaceNet (PuLID Flux)

工作流标识 `PulidFluxFaceNetLoader`　·　菜单 `pulid`

![Load FaceNet (PuLID Flux) · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `provider` | `COMBO` | 下拉选项 |
| 输出 1 | `FACEANALYSIS` | `FACEANALYSIS` | — |

<a name="node-5"></a>

### Load InsightFace (PuLID Flux)

工作流标识 `PulidFluxInsightFaceLoader`　·　菜单 `pulid`

![Load InsightFace (PuLID Flux) · 接线图](art/node-005.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `provider` | `COMBO` | 下拉选项 |
| 输出 1 | `FACEANALYSIS` | `FACEANALYSIS` | — |

<a name="node-6"></a>

### Load PuLID Flux Model

工作流标识 `PulidFluxModelLoader`　·　菜单 `pulid`

![Load PuLID Flux Model · 接线图](art/node-006.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pulid_file` | `COMBO` | 下拉选项 |
| 输出 1 | `PULIDFLUX` | `PULIDFLUX` | — |

<a name="node-7"></a>

### Pulid Flux Face Detector

工作流标识 `PulidFluxFaceDetector`　·　菜单 `pulid`

![Pulid Flux Face Detector · 接线图](art/node-007.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `face_analysis` | `FACEANALYSIS` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `options` | `OPTIONS` | — |
| 输出 1 | `embed_face` | `IMAGE` | 列表 |
| 输出 2 | `align_face` | `IMAGE` | 列表 |
| 输出 3 | `face_bbox_image` | `IMAGE` | 列表 |

<a name="node-8"></a>

### Pulid Flux Options

工作流标识 `PulidFluxOptions`　·　菜单 `pulid`

![Pulid Flux Options · 接线图](art/node-008.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_faces_order` | `COMBO` | 下拉选项 |
| 必填 | `input_faces_index` | `INT` | 0 ～ 1000 |
| 必填 | `input_faces_align_mode` | `INT` | 0 ～ 1 |
| 输出 1 | `OPTIONS` | `OPTIONS` | — |

[返回节点索引](../README.md#catalog)
