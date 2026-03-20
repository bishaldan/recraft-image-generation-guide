# API Overview

This guide summarizes the Recraft API from a builder's point of view and focuses on the endpoints most useful for public-facing product features.

## Base URL

```text
https://external.api.recraft.ai/v1
```

## Authentication

Recraft uses bearer tokens:

```http
Authorization: Bearer RECRAFT_API_TOKEN
```

According to the official Getting Started guide, you obtain API tokens from your Recraft profile, and multiple tokens can share the same API units balance.

## Two Main Request Shapes

### JSON requests

Use JSON for text-to-image generation:

```http
POST /images/generations
Content-Type: application/json
```

Typical fields:

- `prompt`
- `model`
- `size`
- `n`
- `response_format`
- `negative_prompt`
- `controls`
- `style` or `style_id`

### Multipart requests

Use `multipart/form-data` when uploading source images or masks:

- `/styles`
- `/images/imageToImage`
- `/images/inpaint`
- `/images/replaceBackground`
- `/images/generateBackground`
- `/images/vectorize`
- `/images/removeBackground`
- `/images/crispUpscale`
- `/images/creativeUpscale`
- `/images/eraseRegion`
- `/images/variateImage`

## Supported Response Formats

The official endpoint docs repeatedly list two response modes:

- `url`
- `b64_json`

Use `url` when your app is comfortable handling signed image URLs. Use `b64_json` when you want to keep everything inside your own pipeline and immediately write files or proxy them onward.

## OpenAI Client Compatibility

Recraft documents that the OpenAI Python client can be used against Recraft's base URL:

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://external.api.recraft.ai/v1",
    api_key="YOUR_RECRAFT_API_TOKEN",
)
```

Important: the official docs also caution that not every parameter or behavior lines up perfectly, so for production work a native REST wrapper is often easier to reason about.

## One Important Compatibility Detail

The current Generate Image documentation notes that `controls` are available across all models but are only **partially supported for V4**. If a workflow depends heavily on fine-grained generation controls and style handling, validate behavior with your exact model choice instead of assuming parity across every family.

## Model Families

Per the official Getting Started page, Recraft currently exposes three model generations:

- V4, V4 Vector, V4 Pro, V4 Pro Vector
- V3, V3 Vector
- V2, V2 Vector

The same page describes V4 as the latest family, with V4 and V4 Pro splitting into 1 MP and 4 MP output tiers.

## Operational Constraints You Should Design Around

The official Appendix currently documents:

- Prompt limits of 10,000 characters for V4-family models
- Prompt limits of 1,000 characters for V2 and V3 families
- Around 24-hour asset retention
- Publicly accessible signed asset URLs
- Rate limits of 100 images per minute and 5 requests per second

If you are building a real product, design as if these may change and treat the official docs as the source of truth for current limits.
