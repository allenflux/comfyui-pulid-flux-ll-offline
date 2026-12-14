# ComfyUI\_PuLID\_Flux\_ll · 接线图册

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

```mermaid
flowchart LR
    N["Apply PuLID Flux"]
    A["model · MODEL<br/>pulid_flux · PULIDFLUX<br/>eva_clip · EVA_CLIP<br/>face_analysis · FACEANALYSIS<br/>另有 4 项"] -->|必填| N
    B["attn_mask · MASK<br/>options · OPTIONS"] -->|可选| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Fix PuLID Flux Patch"]
    A["model · MODEL"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-3"></a>

### Load Eva Clip (PuLID Flux)

工作流标识 `PulidFluxEvaClipLoader`　·　菜单 `pulid`

```mermaid
flowchart LR
    N["Load Eva Clip (PuLID Flux)"]
    N -->|输出| Z["EVA_CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `EVA_CLIP` | `EVA_CLIP` | — |

<a name="node-4"></a>

### Load FaceNet (PuLID Flux)

工作流标识 `PulidFluxFaceNetLoader`　·　菜单 `pulid`

```mermaid
flowchart LR
    N["Load FaceNet (PuLID Flux)"]
    A["provider · COMBO"] -->|必填| N
    N -->|输出| Z["FACEANALYSIS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `provider` | `COMBO` | 下拉选项 |
| 输出 1 | `FACEANALYSIS` | `FACEANALYSIS` | — |

<a name="node-5"></a>

### Load InsightFace (PuLID Flux)

工作流标识 `PulidFluxInsightFaceLoader`　·　菜单 `pulid`

```mermaid
flowchart LR
    N["Load InsightFace (PuLID Flux)"]
    A["provider · COMBO"] -->|必填| N
    N -->|输出| Z["FACEANALYSIS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `provider` | `COMBO` | 下拉选项 |
| 输出 1 | `FACEANALYSIS` | `FACEANALYSIS` | — |

<a name="node-6"></a>

### Load PuLID Flux Model

工作流标识 `PulidFluxModelLoader`　·　菜单 `pulid`

```mermaid
flowchart LR
    N["Load PuLID Flux Model"]
    A["pulid_file · COMBO"] -->|必填| N
    N -->|输出| Z["PULIDFLUX"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pulid_file` | `COMBO` | 下拉选项 |
| 输出 1 | `PULIDFLUX` | `PULIDFLUX` | — |

<a name="node-7"></a>

### Pulid Flux Face Detector

工作流标识 `PulidFluxFaceDetector`　·　菜单 `pulid`

```mermaid
flowchart LR
    N["Pulid Flux Face Detector"]
    A["face_analysis · FACEANALYSIS<br/>image · IMAGE<br/>options · OPTIONS"] -->|必填| N
    N -->|输出| Z["embed_face · IMAGE<br/>align_face · IMAGE<br/>face_bbox_image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Pulid Flux Options"]
    A["input_faces_order · COMBO<br/>input_faces_index · INT<br/>input_faces_align_mode · INT"] -->|必填| N
    N -->|输出| Z["OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_faces_order` | `COMBO` | 下拉选项 |
| 必填 | `input_faces_index` | `INT` | 0 ～ 1000 |
| 必填 | `input_faces_align_mode` | `INT` | 0 ～ 1 |
| 输出 1 | `OPTIONS` | `OPTIONS` | — |

[返回节点索引](../README.md#catalog)
