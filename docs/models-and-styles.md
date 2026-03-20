# Models And Styles

## Current Model Families

The official Recraft docs group the available models into three generations:

| Family | Official Positioning | Prompt Limit |
| --- | --- | --- |
| V4 / V4 Vector | Fast, latest-generation output for everyday work | 10,000 |
| V4 Pro / V4 Pro Vector | Higher-resolution, print-ready output | 10,000 |
| V3 / V3 Vector | Strong style support and image editing workflows | 1,000 |
| V2 / V2 Vector | Earlier generation, still available for compatibility | 1,000 |

According to the official Getting Started page, V4 is the current flagship family and V4 Pro is the higher-resolution tier.

## When To Choose Each Family

### Choose V4 or V4 Pro when:

- you want the latest general-purpose quality
- you do not depend on curated styles
- you want larger prompt budgets
- you want cleaner defaults for product and marketing generation

### Choose V3 when:

- you need background editing or inpainting
- you want access to V3 styles
- you want text layout support
- you need compatibility with style-based brand workflows

### Choose V2 when:

- you want older curated style families
- you are maintaining a legacy integration
- you want to reproduce older results more closely

## Styles: The Most Important Caveat

The current official Styles page says:

- styles are **not yet supported for V4 models**
- curated and custom style workflows are available for V2 and V3 families

That means model choice is not just about quality. It is also about feature compatibility.

## Style Strategy

### If you care about raw prompt following

Prefer V4 or V4 Pro.

### If you care about aesthetic consistency

Prefer V3 or V2 with `style` or `style_id`.

### If you want vector outputs

Use vector model families directly when possible:

- `recraftv4_vector`
- `recraftv4_pro_vector`
- `recraftv3_vector`
- `recraftv2_vector`

## Curated Style Families Mentioned In The Official Docs

The official Styles page lists examples such as:

- V3 raster: `Photorealism`, `Illustration`, `Hand-drawn`, `Punk Graphic`
- V3 vector: `Vector art`, `Line art`, `Engraving`
- V2 raster: `3D render`, `Kawaii`, `Watercolor`, `Voxel art`
- V2 vector: `Icon`, `Doodle`, `Colored outline`, `Gradient shape`

Use the live Styles page for the full list because style availability can evolve.

## Size Support Highlights

The Appendix documents supported aspect ratios such as:

- `1:1`
- `4:5`
- `5:4`
- `16:9`
- `9:16`
- `3:2`
- `2:3`

For V4 raster models, common exact output sizes include:

- `1024x1024`
- `1344x768`
- `768x1344`
- `1216x896`
- `896x1216`

For V4 Pro, the same aspect ratios are available at larger exact dimensions, including `2048x2048` for square generation.
