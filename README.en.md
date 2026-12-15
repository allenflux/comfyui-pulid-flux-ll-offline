# PuLID Flux ll

[简体中文](README.md) · English

## About

Use PuLID to condition FLUX generation on a portrait reference. Extract identity features and apply them to the model before sampling.

**Features**

- Load the face analyzer and EVA-CLIP encoder separately
- Set identity guidance strength with `weight`
- Restrict guidance by attention mask and sampling interval

<details>
<summary>Supported options for common parameters</summary>

- [Load InsightFace (PuLID Flux)](docs-en/ports-01.md#node-5) · `provider`  
  `CPU` · `CUDA` · `ROCM`

</details>

<a name="catalog"></a>

[Browse all 8 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Generate a new scene from a portrait</summary>

1. Prepare a portrait reference.
2. Load face analysis and vision encoders.
3. Extract and apply identity features.
4. Sample a portrait in a new setting.

Nodes · [Load PuLID Flux Model](docs-en/ports-01.md#node-6) · [Load InsightFace (PuLID Flux)](docs-en/ports-01.md#node-5) · [Load Eva Clip (PuLID Flux)](docs-en/ports-01.md#node-3) · [Apply PuLID Flux](docs-en/ports-01.md#node-1)

![Generate a new scene from a portrait (Chinese diagram)](docs-cn/art/workflow.svg)

![Load PuLID Flux Model wiring diagram](docs-cn/art/node-006.svg)

</details>

<details>
<summary>Configure face ordering</summary>

Configure right-to-left face ordering with index `0` and alignment mode `1`.

Example node · [Pulid Flux Options](docs-en/ports-01.md#node-8)

![Configure face ordering](docs-cn/art/node-008.svg)

</details>

## ComfyUI workflow

[Configure face ordering · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/078-pulid-options.json)

The preview should contain `right-left`.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-pulid-flux-ll-offline@1.2.1 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Apply PuLID Flux`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
