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

---

## 2. The "Crop-and-Paste Test" (Browser Side-by-Side Check)

Open the rendered page at desktop (`1440x900`) and mobile (`375x812`), capture screenshots, and compare them directly beside the original Pinterest reference image(s).

Ask these 5 diagnostic questions for **every section and derived component**:

1. **Surface & Material Match:** Does the canvas and card surface carry the same warmth/darkness and texture (paper grain, pixel grid, crisp flat cream, torn edge) as the reference—or did it flatten into plain `#ffffff` / `#111111`?
2. **Edge & Elevation Fidelity:** Do borders, corner radii, and shadows match the reference's exact physics (e.g., crisp `6px 6px 0` offset shadow vs. generic blurred drop shadow; `0px` sharp corners vs. accidental `8px` rounding)?
3. **Typographic Voice & Scale:** Is the contrast between Display headings (`--font-display`) and Body/Micro text unmistakable? Are display headlines tight and expressive rather than timid `24px` labels?
4. **Derived Component Belonging (The Crop Test):** Pick the component least present in the original Pinterest image (e.g., a Form, Modal, Filter Bar, or Footer). If you cropped it and pasted it onto the Pinterest reference image, would a viewer believe the original designer drew it? If it looks like stock Bootstrap/Tailwind/`shadcn`, rebuild its chrome using [derivation-playbook.md](./derivation-playbook.md).
5. **Signature Asset Cohesion:** Do icons, dividers, illustrations, or photo treatments share one coherent world (stroke weight, pixel density, color temperature, framing), with zero emoji icons or mismatched stock clipart?

---

## 3. Human Usability & Responsive Checklist

Preserve the theme's artistic personality while verifying real-world usability:

- **Text Over Media / Textures:** Wherever text sits over photography, collages, or busy pixel art, verify `>= 4.5:1` contrast at the **worst** spot of the background (use a themed solid badge, framed plaque, or subtle tonal scrim—never unreadable floating text).
- **Interactive States:** Tab through every button, link, input, tab, and modal trigger with the keyboard. Confirm `:focus-visible` is clearly visible (`>= 3:1`) and styled in character.
- **Touch & Mobile Reflow (`375px`):**
  - Zero horizontal page overflow (`document.documentElement.scrollWidth <= window.innerWidth`).
  - Interactive controls meet `44x44px` minimum tap area with `>= 8px` separation.
  - Large display headings (`clamp(...)`) wrap cleanly without clipping or single-letter orphans.
  - Decorative margin sprites/ornaments (like floating arcade ships or collage stamps) scale down or tuck neatly on narrow screens instead of overlapping body text.
- **Motion Respect:** Confirm `@media (prefers-reduced-motion: reduce)` disables continuous or sweeping animations while keeping instant/subtle state feedback intact.
