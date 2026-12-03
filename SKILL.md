---
name: productverse
description: Design and implement an interactive 3D product presentation for the web, choosing Three.js, React Three Fiber, or direct WebGL based on the existing stack and asset needs. Use for product viewers, configuration previews, and spatial storytelling; do not invent physical properties or replace a static product fallback.
---

# ProductVerse

Build the product presentation around the buyer's question: what should they notice, compare, or configure? A rotating model without useful product information is not a product experience.

## Workflow

1. Confirm the user has rights to the model, texture, and product imagery. Inspect file formats, scale, polygon count, texture size, and current framework.
2. Choose the simplest suitable renderer. Reuse installed Three.js/R3F if present; prefer a direct WebGL approach only when the project explicitly needs a dependency-free scene. Do not add both Three.js and R3F.
3. Define the initial camera, orbit limits, lighting, material, labels, touch interaction, keyboard support, loading state, and static fallback before coding.
4. Keep product facts, price, availability, and configuration states sourced from the app data. Do not infer a material or dimension from a placeholder mesh.
5. Implement bounded rotation and zoom, make controls usable by keyboard and touch, and honor reduced motion. Provide a static image or descriptive fallback when WebGL is unavailable.
6. Test real assets in the app at desktop and mobile sizes. Profile the actual scene before making performance claims; disclose device and browser.

## Sample

`demo/index.html` is a dependency-free WebGL mock with three procedural placeholder forms. It demonstrates interaction and fallback mechanics only; it is not a photoreal product viewer. Use the reference checklist in [references/viewer-checklist.md](references/viewer-checklist.md) for actual models.
