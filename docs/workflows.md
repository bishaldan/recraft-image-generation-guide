# Common Workflows

This page reframes Recraft endpoints into product workflows.

## 1. Text To Image

Use when the user starts with a prompt only.

Recommended flow:

1. Collect prompt, size, and number of outputs.
2. Choose model family based on quality vs style support.
3. Add optional `negative_prompt` and `controls`.
4. Store the returned metadata and asset URLs.

Best endpoint:

- `/images/generations`

## 2. Prompt + Brand Color Constraints

Use when design consistency matters more than unrestricted creativity.

Recommended knobs:

- `controls.colors`
- `controls.background_color`
- `style` or `style_id` for V2 or V3 families

This is where the original prototype was headed, but it mixed Google Sheets ingestion and generation into one script. For a public guide, that flow is better separated into:

- input collection
- request construction
- generation
- output persistence

## 3. In-App Editing

Use when the user uploads an image and wants targeted changes.

Recommended endpoints:

- `/images/imageToImage`
- `/images/inpaint`
- `/images/replaceBackground`
- `/images/generateBackground`
- `/images/eraseRegion`

Recommended UX:

- let the user preview a mask
- validate dimensions before sending
- explain which endpoints require a prompt and which do not

## 4. Post-Processing

Use when the image already exists and needs cleanup or delivery preparation.

Recommended endpoints:

- `/images/removeBackground`
- `/images/crispUpscale`
- `/images/creativeUpscale`
- `/images/vectorize`

Suggested pipeline:

1. Generate or upload source image.
2. Remove background if needed.
3. Upscale if resolution is insufficient.
4. Vectorize when SVG output is appropriate.

## 5. Variation-Driven Creative Iteration

Use when the user likes the current output but wants alternatives.

Recommended endpoint:

- `/images/variateImage`

This is especially useful for:

- packaging explorations
- campaign concept expansion
- preserving subject identity while changing layout or framing

If you want the original image plus an explicit new prompt, reach for `/images/imageToImage` instead of `/images/variateImage`.

## 6. Account And Cost Awareness

Use `/users/me` to expose the user's credits balance in your app or internal tooling. If you are building a team-facing integration, pair this with your own cost reporting because generation cost depends on model family and endpoint type.

## 7. Custom Style Workflow

Use when a team needs repeatable aesthetics and has a reference set of approved visuals.

Recommended endpoint:

- `/styles`

Basic flow:

1. Upload up to 5 reference images.
2. Store the returned style ID in your own system.
3. Use that style ID with compatible V2 or V3 model families.
