![Recraft Image Generation Guide](./assets/banner.svg)

# Recraft Image Generation API Guide

[![Python](https://img.shields.io/badge/python-3.10%2B-0b7285.svg)](./pyproject.toml)
[![License](https://img.shields.io/badge/license-MIT-1f6feb.svg)](./LICENSE)
[![Docs](https://img.shields.io/badge/docs-verified%20against%20official%20sources-f97316.svg)](./docs/official-sources.md)

A polished public resource for developers, product builders, and technical creators who want to use the Recraft API for image generation, editing, vectorization, and production workflows.

This repository started from a small internal prototype and has been rebuilt into a documentation-first, example-rich guide. It explains what the Recraft API can do, how to choose the right model, how to structure production-safe requests, and how to ship image generation features with cleaner architecture.

Verified against Recraft's official documentation on **March 20, 2026**:

- [Getting started](https://www.recraft.ai/docs/api-reference/getting-started)
- [Endpoints](https://www.recraft.ai/docs/api-reference/endpoints)
- [Styles](https://www.recraft.ai/docs/api-reference/styles)
- [Pricing](https://www.recraft.ai/docs/api-reference/pricing)
- [Appendix](https://www.recraft.ai/docs/api-reference/appendix)
- [Swagger](https://external.api.recraft.ai/)

## What You Get

- A clean Python starter client in [`src/recraft_image_generation/client.py`](./src/recraft_image_generation/client.py)
- Ready-to-run `curl` examples in [`examples/curl`](./examples/curl)
- Ready-to-run Python examples in [`examples/python`](./examples/python)
- Detailed guides for models, endpoints, prompting, and production use in [`docs`](./docs)
- Architecture and workflow diagrams in [`assets`](./assets)
- A written analysis of the original prototype and what changed in [`docs/legacy-project-analysis.md`](./docs/legacy-project-analysis.md)

## Architecture

![System architecture](./assets/system-architecture.svg)

The API surface is straightforward:

1. Your app or script authenticates with a bearer token.
2. It sends JSON requests for text-to-image generation or multipart requests for editing and image-processing endpoints.
3. Recraft returns image metadata and either signed asset URLs or base64 payloads, depending on `response_format`.
4. Your application stores metadata, proxies downloads if needed, and presents results in your own UX.

## Quick Start

### 1. Install the starter package

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Add your API token

```bash
cp .env.example .env
```

Set `RECRAFT_API_TOKEN` in `.env`.

### 3. Generate your first image

```bash
PYTHONPATH=src python examples/python/generate_image.py
```

Or with `curl`:

```bash
bash examples/curl/generate-image.sh
```

### 4. Check your credits

```bash
PYTHONPATH=src python -m recraft_image_generation me
```

## Core Capabilities

| Capability | Endpoint | Input Type | Good For |
| --- | --- | --- | --- |
| Text to image | `/images/generations` | JSON | Product art, marketing visuals, concept boards, creative iteration |
| Image to image | `/images/imageToImage` | Multipart | Prompt-guided variations with source-image structure preserved |
| Inpainting | `/images/inpaint` | Multipart | Replace or regenerate masked parts of an image |
| Replace background | `/images/replaceBackground` | Multipart | Swap a photo backdrop while keeping the subject |
| Generate background | `/images/generateBackground` | Multipart | Extend or rebuild the surroundings around a foreground subject |
| Create style | `/styles` | Multipart | Build reusable custom styles from reference images |
| Vectorize | `/images/vectorize` | Multipart | Turn raster assets into SVG output |
| Remove background | `/images/removeBackground` | Multipart | Cutouts for ecommerce or design workflows |
| Crisp upscale | `/images/crispUpscale` | Multipart | Cheap sharpening and resolution cleanup |
| Creative upscale | `/images/creativeUpscale` | Multipart | Higher-cost detail enhancement |
| Erase region | `/images/eraseRegion` | Multipart | Mask-based cleanup without prompt input |
| Variate image | `/images/variateImage` | Multipart | Preserve concept while exploring alternatives |
| Account info | `/users/me` | GET | Credit balance and basic account metadata |

## Model Selection

| Model Family | Best For | Notes |
| --- | --- | --- |
| `recraftv4` | Everyday raster generation | 1 MP output tier with 10,000-character prompt limit |
| `recraftv4_vector` | Everyday vector generation | V4 vector model; styles are not supported |
| `recraftv4_pro` | Print-ready raster assets | 4 MP output tier and best quality |
| `recraftv4_pro_vector` | Print-ready vector assets | Highest-end vector output tier |
| `recraftv3` | Style-driven raster workflows | Supports V3 styles, text layout, background editing |
| `recraftv3_vector` | Style-driven vector workflows | Supports V3 vector styles |
| `recraftv2` | Older raster workflows | Legacy compatibility and older style families |
| `recraftv2_vector` | Older vector workflows | Legacy compatibility and icon/vector style families |

Important: according to the official Styles page, **styles are not yet supported for V4 models**. If your workflow depends on curated or custom styles, use the relevant V2 or V3 model family instead.

## Production Notes

- Recraft uses bearer token auth: `Authorization: Bearer RECRAFT_API_TOKEN`
- Official docs say generated assets are currently stored for about 24 hours
- Official docs also note that direct asset links are publicly accessible but cryptographically signed
- Current documented rate limits are 100 images per minute per user and 5 requests per second
- Recraft supports both `url` and `b64_json` response formats on key image endpoints
- Official endpoint docs say `controls` are available on all models but only partially supported on V4
- The docs explicitly warn that OpenAI's Python client can work with Recraft's base URL, but not every parameter maps perfectly

## Documentation Map

- [`docs/api-overview.md`](./docs/api-overview.md)
- [`docs/endpoints.md`](./docs/endpoints.md)
- [`docs/models-and-styles.md`](./docs/models-and-styles.md)
- [`docs/workflows.md`](./docs/workflows.md)
- [`docs/prompting-and-best-practices.md`](./docs/prompting-and-best-practices.md)
- [`docs/security-and-production.md`](./docs/security-and-production.md)
- [`docs/legacy-project-analysis.md`](./docs/legacy-project-analysis.md)
- [`docs/official-sources.md`](./docs/official-sources.md)

## Example Repository Layout

```text
.
├── README.md
├── assets/
├── docs/
├── examples/
│   ├── curl/
│   └── python/
├── src/recraft_image_generation/
└── tests/
```

## Why This Repo Exists

The original repository proved the idea: read some inputs, call Recraft, and save the results. What it did not yet offer was a public-quality learning resource. This rebuild fixes that by removing committed output artifacts, removing hardcoded secrets, replacing machine-specific paths, and restructuring everything around verified documentation and reusable examples.

If you want to publish this into a new GitHub repository, pass me the new repository link and I can prepare the push steps from here.
