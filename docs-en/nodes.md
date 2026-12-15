# PuLID Flux ll · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<a name="group-1"></a>

### pulid

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Apply PuLID Flux](ports-01.md#node-1) | `ApplyPulidFlux` | 8 / 2 | `MODEL` |
| [Fix PuLID Flux Patch](ports-01.md#node-2) | `FixPulidFluxPatch` | 1 / 0 | `MODEL` |
| [Load Eva Clip (PuLID Flux)](ports-01.md#node-3) | `PulidFluxEvaClipLoader` | 0 / 0 | `EVA_CLIP` |
| [Load FaceNet (PuLID Flux)](ports-01.md#node-4) | `PulidFluxFaceNetLoader` | 1 / 0 | `FACEANALYSIS` |
| [Load InsightFace (PuLID Flux)](ports-01.md#node-5) | `PulidFluxInsightFaceLoader` | 1 / 0 | `FACEANALYSIS` |
| [Load PuLID Flux Model](ports-01.md#node-6) | `PulidFluxModelLoader` | 1 / 0 | `PULIDFLUX` |
| [Pulid Flux Face Detector](ports-01.md#node-7) | `PulidFluxFaceDetector` | 3 / 0 | `IMAGE` |
| [Pulid Flux Options](ports-01.md#node-8) | `PulidFluxOptions` | 3 / 0 | `OPTIONS` |
