# Visual Motif Engineering (Theme-Agnostic Realization Guide)

Color palettes and fonts alone produce a **"Color-Only Shell"**—a generic layout merely tinted to resemble a moodboard. True visual fidelity comes from extracting and building the **non-UI visual elements** present in the user's reference images: background materiality, layout framing ornaments, procedural graphics, and treated focal objects.

This guide is **100% theme-agnostic**. Never invent motifs from unrelated aesthetics; extract **only** the visual elements observed in the user's uploaded reference images and route each one to the right technical realization path.

---

## 1. The 4 Universal Visual Element Categories

Inspect every reference image and catalog its distinctive non-UI elements into these four buckets (target **3–6 concrete motifs** per project):

| Category | What to Look For in ANY Reference Image | Typical Implementation Target |
| :--- | :--- | :--- |
| **1. Canvas & Spatial Field** | Surface materiality & backdrop patterns: paper grain, fine coordinate/millimeter grids, dot matrices, starfields, CRT scanlines, halftone gradients, dither fields, warm vignette lighting. | Reusable canvas utility/wrapper in `src/components/motifs/` using CSS patterns, inline SVG `<pattern>`, or SVG `<filter>` (`feTurbulence`). |
| **2. Structural & Editorial Chrome** | Non-standard framing & spatial markers: overshooting hairline grid dividers, ruler tick-mark borders, registration `+` crosshairs, rotated 90° margin rails, specimen/figure index tags (`01`, `1-1`), torn/jagged section dividers, arcade HUD bars, circular stamps, corner brackets. | Composable layout/ornament components in `src/components/motifs/` styled strictly with semantic CSS tokens (`var(--ink-primary)`, `var(--border-default)`). |
| **3. Procedural / Geometric Vector Graphics** | Exact geometric, mathematical, diagrammatic, technical, or pixel-grid visuals: spirals, orbital arcs, concentric diagrams, waveforms, line-weight scales, dimension callouts, crisp pixel-art icons/sprites, emblems, custom dividers. | Procedural inline SVG (`viewBox`, exact math/coordinates, `currentColor` / CSS tokens, `shape-rendering="crispEdges"` for pixel art) or lightweight HTML5 `<canvas>`. |
| **4. Focal Objects & Illustrative / Sculptural Media** | Organic, 3D, sculptural, painted, photographic, risograph/engraved, collage, or voxel subjects that anchor sections or overlap grid boundaries. | **Never hand-coded as naive SVG paths.** Route through the **Focal Object Pipeline** in Section 3 below. |

---

## 2. Hard Rule: The Anti-Naive-SVG Law

LLMs frequently attempt to draw realistic, 3D, or organically shaded objects (figurines, botanical studies, statues, devices, faces, dice, planets, complex props) by guessing raw `<svg><path d="M... C..."/>` coordinates. This almost always produces crude clipart that destroys the reference's polish.

- **Use Procedural SVG ONLY for:** geometric/mathematical diagrams, grids, crosshairs, rulers, technical schematics, clean flat emblems/stamps, torn/wave masks, and low-res grid-aligned pixel sprites.
- **NEVER use naive hand-drawn SVG `<path>` for:** photorealistic, sculpted, 3D-shaded, painted, halftone-engraved, voxel, or complex organic focal objects. Always use Section 3 instead.

---

## 3. Focal Object Realization Pipeline (3 Paths)

When the reference images feature distinctive focal objects or illustrative treatments, choose the best path available in the project environment:

### Path A — Locked-Medium Image Generation (Best for Custom Objects)
When an image generation tool is available (and the user approves asset generation):
1. Write a **Locked Art-Direction Prompt** in `DESIGN.md` capturing:
   - Exact **medium & rendering technique** from the reference (e.g., monochrome horizontal line-engraving, risograph halftone, isometric voxel render, botanical ink etching, matte studio cutout).
   - Exact **palette constraint** (matching `design-tokens.css` hex values).
   - **Clean isolation background** (pure white `#FFFFFF` for light canvases, pure black `#000000` for dark canvases, or transparent PNG) so edges integrate cleanly.
2. Blend the generated asset seamlessly into the themed canvas:
   - On light canvases with white-background assets: apply `mix-blend-mode: multiply` so white disappears into textured paper/grid backgrounds.
   - On dark canvases with black-background luminous assets: apply `mix-blend-mode: screen` or `lighten`.
   - Always size images explicitly (`width`/`height` or `aspect-ratio`) to prevent layout shift (CLS).

### Path B — Deterministic CSS / SVG Treatment Pipeline (Unifies Any Photo, Cutout, or Render)
When working with user-supplied photos, stock cutouts, or neutral renders that do not yet match the reference's print/color treatment, wrap them in a reusable `<TreatedMedia>` motif component using inline SVG filters + CSS overlays:
- **Monochrome / Duotone Print Mapping:** Use an inline `<svg><filter><feColorMatrix type="matrix" .../></filter></svg>` (or `feComponentTransfer` with `<feFuncR/G/B type="table">`) to map grayscale luminance strictly between `--ink-primary` / `--accent-primary` (shadows) and `--surface-canvas` (highlights).
- **Engraving / Scanline / Halftone / Grain Overlay:** Layer a `pointer-events: none` CSS `repeating-linear-gradient` (horizontal engraving lines or CRT scanlines) or tiny repeating SVG dot/noise `<pattern>` over the object with `mix-blend-mode` and subtle opacity.
- **Cutout / Collage / Frame Treatment:** Apply SVG `clip-path` (torn edge, notched corner, arch, stamp perforation) or physical rotation (`-2deg` to `2deg`) when observed in the reference.

### Path C — Lightweight Interactive 3D / Canvas (Optional for Signature Hero Objects)
When the reference centers on an iconic 3D object, planetary body, wireframe geometry, or kinetic prop and the project stack supports it (e.g., Three.js / WebGL / 2D Canvas):
- Render clean procedural geometry (lathe, icosahedron, wireframe mesh, particle starfield) shaded strictly in the theme's CSS tokens (custom toon, wireframe, dither, or halftone shader).
- Always provide a static fallback or paused state under `@media (prefers-reduced-motion: reduce)` and cap DPR (`<= 2`) for mobile performance.

---

## 4. Literal vs. Domain-Translated Subject Check (Mandatory at Gate 1)

References often come from a different subject matter than the website being built (e.g., a film poster, magazine spread, or museum diagram used as inspiration for a SaaS app or developer portfolio).

Whenever reference images include recognizable focal objects or subject-specific text/diagrams, **explicitly ask the user at Gate 1**:
1. **Domain-Translated (usually strongest for real products):** Preserve the **exact visual medium, color treatment, grid placement, and compositional weight**, but swap the subject matter to fit the user's website domain.
2. **Literal Motif Retention:** Keep the reference's symbolic objects/diagrams as pure artistic motifs.

---

## 5. Compositional & Responsive Discipline for Motifs

Visual motifs must elevate the layout without sabotaging usability:

- **Layering & Z-Index Hierarchy:** Background fields stay at `z-0` with `pointer-events: none` and `aria-hidden="true"`. Focal objects may intentionally overlap/bleed across grid rules or container edges (if the reference does so), **never** covering interactive buttons or obscuring body text below `4.5:1` contrast.
- **Accessibility:** Purely decorative motifs must carry `aria-hidden="true"` (and `alt=""` for decorative `<img>`). Meaningful diagrams or figure callouts must carry concise accessible labels.
- **Mobile Graceful Reflow (`375px`):**
  - Outer margin ornaments (vertical margin rails, floating side sprites, wide schematic overlays) must scale down, move inline as compact section headers/dividers, or hide cleanly below `768px–1024px`—never causing horizontal overflow (`scrollWidth > innerWidth`).
  - Keep focal objects visible on mobile (scaled cleanly and stacked above or between copy blocks) so mobile does not degrade back into a plain generic template.
- **Motion Restraint:** Subtle parallax, slow orbital rotation, or hairline draw-in on scroll are great when matching the theme; always respect `prefers-reduced-motion: reduce`.
