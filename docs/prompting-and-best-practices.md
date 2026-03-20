# Prompting And Best Practices

Recraft is flexible, but clearer prompts still outperform overloaded prompts.

## Prompt Template

A practical structure:

```text
Subject + context + composition + lighting + medium/style cues + constraints
```

Example:

```text
Premium product photo of a glass perfume bottle on travertine stone, soft side lighting, shallow depth of field, luxury editorial composition, clean negative space
```

## Use Negative Prompts Sparingly

Good negative prompts usually remove obvious failure modes:

- watermark
- blurry
- low contrast
- cropped subject
- extra fingers

Avoid turning negative prompts into a second prompt. If the exclusion list becomes huge, the main prompt is usually underspecified.

## Use Controls When The Prompt Alone Is Too Loose

The official docs describe two controls that work across all models:

- `colors`
- `background_color`

They are especially useful for:

- brand-aligned assets
- packaging concepts
- landing-page illustrations
- repeatable internal tooling

## Text Layout Has Sharp Constraints

According to the official endpoint docs:

- text layout is available on V3 and V3 Vector only
- each text element is a single word
- each word gets a four-point bounding polygon
- unsupported characters trigger validation errors

This feature is powerful, but it is not a drop-in substitute for professional typography systems. Use it for layout-aware concepting, not final production typesetting.

## Prompting Strategy By Use Case

### Marketing visuals

Lead with mood, subject, lighting, and composition.

### Product design

Lead with object form, material, background, viewpoint, and palette.

### Vector assets

Use simple shape language and fewer texture-heavy cues.

### Background editing

Describe only the changed region clearly. Do not rewrite the entire scene unless you want broad change.

## Reproducibility

When the endpoint supports it, store:

- prompt
- negative prompt
- model
- size
- `random_seed`
- response metadata

That will make internal reviews and retries much easier.
