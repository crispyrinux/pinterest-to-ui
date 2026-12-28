# Visual & Code Audit Rubric (Phase 4)

Run this audit before presenting `/styleguide` (Gate 2) and before delivering any finished page (Phase 4). Never rely on reading code alone when a browser preview is available.

---

## 1. Automated Gate (`scripts/audit_tokens.py`)

Run first:
```bash
python "<skill-dir>/scripts/audit_tokens.py" --project-dir "<project-root>" --strict
```

Every item below must equal **0** before proceeding to visual inspection:
- **Contrast failures (`0`):** All semantic text pairs (`>= 4.5:1`) and structural boundary pairs (`>= 3.0:1`) pass WCAG AA.
- **Raw color leaks (`0`):** Zero hardcoded `#hex`, `rgb()`, `hsl()`, or `oklch()` literals in page/component files outside `design-tokens.css` (only explicit swatch demo labels annotated with `/* audit-ignore */` or `{/* audit-ignore */}` are exempt).
- **Unthemed utilities (`0`):** Zero default Tailwind palette classes (`bg-slate-*`, `text-gray-*`, `bg-indigo-*`, etc.).
- **Banned pattern violations (`0`):** Zero occurrences of shadow/blur/gradient/radius utilities prohibited by `DESIGN.md`.
- **Motif adoption failures (`0`):** Every planned motif component declared in `DESIGN.md` Section 4 exists in the codebase and is actually imported/rendered in page or layout files (preventing a Color-Only Shell).

---

## 2. The "Crop-and-Paste Test" & "Anti-Color-Only-Shell Check"

Open the rendered page at desktop (`1440x900`) and mobile (`375x812`), capture screenshots, and compare them directly beside the original Pinterest reference image(s).

Evaluate these **6 diagnostic criteria** for every section and derived component:

1. **Anti-Color-Only-Shell Check (Critical Fail Condition):** Look at the page from arms' length beside the Pinterest references. Does it visibly carry the reference's **signature non-UI visual elements** (backdrop field/texture, structural framing/ornaments, procedural graphics, and style-matched focal objects)—or is it just a plain generic layout tinted with the reference's colors and fonts? **A color-only shell FAILS this audit and must be enriched using `src/components/motifs/` before delivery.**
2. **Surface & Material Match:** Does the canvas and card surface carry the same warmth/darkness and texture (paper grain, fine grid, crisp flat cream, torn edge, halftone, etc.) as the reference—or did it flatten into plain `#ffffff` / `#111111`?
3. **Edge & Elevation Fidelity:** Do borders, corner radii, and shadows match the reference's exact physics (e.g., crisp hard offset shadows vs. blurred drop shadows; overshooting hairlines vs. closed rounded boxes)?
4. **Typographic Voice & Compositional Type:** Is the contrast between Display headings (`--font-display`) and Body/Micro text unmistakable? Are any special typographic mechanics from the reference (vertical margin rails, index numbering, condensed display scale) preserved?
5. **Derived Component Belonging (The Crop Test):** Pick the component least present in the original Pinterest image (e.g., a Form, Modal, Filter Bar, or Footer). If you cropped it and pasted it onto the Pinterest reference image, would a viewer believe the original designer drew it? If it looks like stock Bootstrap/Tailwind/`shadcn`, rebuild its chrome using [derivation-playbook.md](./derivation-playbook.md).
6. **Focal Object Craft & Anti-Naive-SVG Check:** Inspect every illustration, diagram, icon, and focal object. Are geometric/technical diagrams crisp and mathematically aligned? Are realistic/3D/sculptural focal objects rendered via proper treated media, image generation (`mix-blend-mode`), or 3D/Canvas—with **zero** crude hand-drawn SVG blobs, mismatched white boxes on textured canvases, or emoji icons?

---

## 3. Human Usability & Responsive Checklist

Preserve the theme's artistic personality while verifying real-world usability:

- **Text Over Media, Grids & Textures:** Wherever text sits over photography, focal objects, or busy patterns, verify `>= 4.5:1` contrast at the **worst** spot of the background (use a themed solid badge, framed plaque, or subtle tonal scrim—never unreadable floating text).
- **Interactive States:** Tab through every button, link, input, tab, and modal trigger with the keyboard. Confirm `:focus-visible` is clearly visible (`>= 3:1`) and styled in character.
- **Touch & Mobile Reflow (`375px`):**
  - Zero horizontal page overflow (`document.documentElement.scrollWidth <= window.innerWidth`).
  - Interactive controls meet `44x44px` minimum tap area with `>= 8px` separation.
  - Large display headings (`clamp(...)`) wrap cleanly without clipping or single-letter orphans.
  - Decorative outer-margin ornaments (vertical rails, side sprites, wide technical overlays) adapt cleanly on narrow screens instead of overlapping body text—while focal motifs remain present in stacked form so mobile keeps its personality.
- **Motion Respect:** Confirm `@media (prefers-reduced-motion: reduce)` disables continuous or sweeping animations while keeping instant/subtle state feedback intact.
