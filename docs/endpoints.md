# Endpoint Reference

This page condenses the current public Recraft endpoint surface into a developer-friendly matrix.

## Endpoint Matrix

| Endpoint | Method | Input | Output | Key Notes |
| --- | --- | --- | --- | --- |
| `/images/generations` | `POST` | JSON | `data[]` images | Main text-to-image endpoint |
| `/styles` | `POST` | Multipart files | Style ID | Upload up to 5 reference images; base style is required |
| `/images/imageToImage` | `POST` | Multipart image + prompt | `data[]` images | V3 and V3 Vector only; requires `strength` |
| `/images/inpaint` | `POST` | Multipart image + mask + prompt | `data[]` images | V3 and V3 Vector only |
| `/images/replaceBackground` | `POST` | Multipart image + prompt | `data[]` images | V3 and V3 Vector only |
| `/images/generateBackground` | `POST` | Multipart image + mask + prompt | `data[]` images | V3 and V3 Vector only |
| `/images/vectorize` | `POST` | Multipart file | `image` result | Raster to SVG |
| `/images/removeBackground` | `POST` | Multipart file | `image` result | Single-step cutout |
| `/images/crispUpscale` | `POST` | Multipart file | `image` result | Cheapest upscale path |
| `/images/creativeUpscale` | `POST` | Multipart file | `image` result | Premium upscale path |
| `/images/eraseRegion` | `POST` | Multipart image + mask | `image` result | No prompt; erase masked area |
| `/images/variateImage` | `POST` | Multipart image + size | `data[]` images | Visual variation without prompt |
| `/users/me` | `GET` | None | User JSON | Credits and account info |

## Documented File Constraints

Based on the current official endpoint docs:

- Most image upload endpoints accept PNG, JPG, or WEBP
- Most editing endpoints require files no larger than 5 MB
- Maximum dimension is generally 4096 px
- Editing masks must match the source image dimensions
- `eraseRegion` requires a black-and-white mask

Important nuance:

- `crispUpscale` currently documents a 4 MP resolution cap and 32 px minimum dimension
- Several other endpoints document 16 MP maximum resolution and 256 px minimum dimension

## Style Creation Inputs

The current official `POST /styles` docs list these base style values:

- `any`
- `realistic_image`
- `digital_illustration`
- `vector_illustration`
- `icon`

## Pricing Snapshot

The official Pricing page currently lists these API unit costs:

| Service | API Units |
| --- | --- |
| Recraft V4 raster generation | 40 per image |
| Recraft V4 Pro raster generation | 250 per image |
| Recraft V4 Vector generation | 80 per image |
| Recraft V4 Pro Vector generation | 300 per image |
| Recraft V3 raster generation | 40 per image |
| Recraft V3 Vector generation | 80 per image |
| Recraft V2 raster generation | 22 per image |
| Recraft V2 Vector generation | 44 per image |
| Raster image to image | 40 per image |
| Vector image to image | 80 per image |
| Style creation | 40 per request |
| Vectorization | 10 per request |
| Background removal | 10 per request |
| Crisp upscale | 4 per request |
| Creative upscale | 250 per request |
| Erase region | 2 per request |
| Variate image | 40 per request |

The same page also states that API units are sold at **1,000 units per USD $1.00** as of March 20, 2026.

## Recommended Pairings

- Use `/images/generations` for greenfield product features.
- Use `/styles` when a team needs reusable aesthetics that go beyond prompt-only steering.
- Use `/images/imageToImage` when the user wants prompt-guided change while preserving composition or identity.
- Use `/images/vectorize` after raster generation when you need SVG-like downstream assets.
- Use `/images/removeBackground` for ecommerce, catalog, and marketplace tooling.
- Use `/images/inpaint` when the user needs precise region edits and can supply a mask.
- Use `/images/variateImage` when the user likes the current composition and wants nearby alternatives instead of a full re-prompt.
