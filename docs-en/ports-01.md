# PuLID Flux ll · Node reference

[Node index](nodes.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `ApplyPulidFlux` · Menu `pulid`

![Apply PuLID Flux · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `pulid_flux` | `PULIDFLUX` | — |
| Required | `eva_clip` | `EVA_CLIP` | — |
| Required | `face_analysis` | `FACEANALYSIS` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `weight` | `FLOAT` | -1.0 to 5.0 |
| Required | `start_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_at` | `FLOAT` | 0.0 to 1.0 |
| Optional | `attn_mask` | `MASK` | Mask |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-2"></a>

### Fix PuLID Flux Patch

Workflow ID `FixPulidFluxPatch` · Menu `pulid`

![Fix PuLID Flux Patch · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-3"></a>

### Load Eva Clip (PuLID Flux)

Workflow ID `PulidFluxEvaClipLoader` · Menu `pulid`

![Load Eva Clip (PuLID Flux) · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `EVA_CLIP` | `EVA_CLIP` | — |

<a name="node-4"></a>

### Load FaceNet (PuLID Flux)

Workflow ID `PulidFluxFaceNetLoader` · Menu `pulid`

![Load FaceNet (PuLID Flux) · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `provider` | `COMBO` | Dropdown |
| Output 1 | `FACEANALYSIS` | `FACEANALYSIS` | — |

<a name="node-5"></a>

### Load InsightFace (PuLID Flux)

Workflow ID `PulidFluxInsightFaceLoader` · Menu `pulid`

![Load InsightFace (PuLID Flux) · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `provider` | `COMBO` | Dropdown |
| Output 1 | `FACEANALYSIS` | `FACEANALYSIS` | — |

<a name="node-6"></a>

### Load PuLID Flux Model

Workflow ID `PulidFluxModelLoader` · Menu `pulid`

![Load PuLID Flux Model · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pulid_file` | `COMBO` | Dropdown |
| Output 1 | `PULIDFLUX` | `PULIDFLUX` | — |

<a name="node-7"></a>

### Pulid Flux Face Detector

Workflow ID `PulidFluxFaceDetector` · Menu `pulid`

![Pulid Flux Face Detector · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `face_analysis` | `FACEANALYSIS` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `options` | `OPTIONS` | — |
| Output 1 | `embed_face` | `IMAGE` | List |
| Output 2 | `align_face` | `IMAGE` | List |
| Output 3 | `face_bbox_image` | `IMAGE` | List |

<a name="node-8"></a>

### Pulid Flux Options

Workflow ID `PulidFluxOptions` · Menu `pulid`

![Pulid Flux Options · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_faces_order` | `COMBO` | Dropdown |
| Required | `input_faces_index` | `INT` | 0 to 1000 |
| Required | `input_faces_align_mode` | `INT` | 0 to 1 |
| Output 1 | `OPTIONS` | `OPTIONS` | — |

[Node index](nodes.md)
