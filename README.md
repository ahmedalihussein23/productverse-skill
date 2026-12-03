# ProductVerse

Plan and build an interactive 3D product presentation around a real customer question, a licensed product model, accessible DOM controls, and a tested static fallback. The demo is a dependency-free WebGL mock with three procedural forms; it does not depict a real product.

## Start

```bash
npx skills add ahmedalihussein23/productverse-skill
```

Open [`demo/index.html`](demo/index.html) locally to rotate a package box, bottle mock, or watch mock by pointer/touch/keyboard. No external models, textures, scripts, or network calls are used.

## Competitive position

HyperFrames publishes an HTML-native video renderer with Three.js and other animation adapters; UI UX Pro Max and design skills cover broader interface design. ProductVerse focuses on product-viewer decisions: licensed model provenance, usable DOM controls, bounded manipulation, asset cost, and a static no-WebGL fallback. The demo uses direct WebGL to stay self-contained; this is not a Three.js performance comparison and no photoreal result is claimed.

## Compatibility

| Target | Status |
|---|---|
| Agent Skills format | Metadata validated locally |
| skills CLI | Public Skills CLI install tested for Codex file placement; runtime behavior inside a live agent was not tested. |
| Codex / Claude Code / Cursor / Copilot / Gemini CLI | Portable instructions; specific runtime behavior not tested |
| Demo | Direct WebGL 1 API; JavaScript syntax and structure tests included; browser rendering not yet exercised here |
| Three.js / React Three Fiber | Skill may guide projects already using them; no bundled sample or runtime compatibility claim |

## Quality checks

```bash
python3 -m unittest discover -s tests -v
```

Tests check three selectable geometries, keyboard/button controls, reduced-motion handling, no external libraries/assets, and JavaScript syntax. They do not test actual device GPU performance, WebGL loss, mobile touch in a browser, or Three.js/R3F.

## Limits and license

The mock geometry is generic and not photoreal. A production viewer still requires a licensed asset, product-accurate scale/specifications, real mobile-device testing, and a supported fallback. MIT licensed; no third-party model or asset included.
