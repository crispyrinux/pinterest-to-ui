# `DESIGN.md` Specification Template

Use this 8-section structure when generating a project's `DESIGN.md` in Phase 1. Keep every rule concrete and falsifiable—write exact hex codes, pixel/rem values, CSS properties, font names, and named motif components rather than vague adjectives.

---

```markdown
# DESIGN.md — <Project Name>

## 1. Visual Theme & Atmosphere
- **Archetype / Reference Identity:** <Concise name describing the exact aesthetic observed in the user's reference images>
- **Emotional Tone & Audience:** <1–2 sentences on who uses this and how the interface should feel>
- **Spatial Rhythm & Density:** <Spacious editorial / Balanced marketing / Dense HUD or specimen layout, plus container max-width, grid architecture, and section padding>
- **Lighting & Materiality:** <Exact surface feel observed in the reference: matte paper grain, flat ink print, dark technical grid, glossy daylight, etc.>

---

## 2. Color Tokens & State Derivation

Map all colors to the semantic custom properties in `design-tokens.css`. Never use raw hex codes inside components.

| Token | Hex | Role & Usage Rules |
| :--- | :--- | :--- |
| `--surface-canvas` | `#______` | Page background canvas |
| `--surface-card` | `#______` | Primary container / card / panel surface |
| `--surface-elevated` | `#______` | Modals, popovers, highlighted feature windows |
| `--surface-muted` | `#______` | Subtle wells, inactive pills, secondary fills |
| `--ink-primary` | `#______` | Headlines and primary body copy (must pass >= 4.5:1 on canvas & card) |
| `--ink-secondary` | `#______` | Supporting copy, metadata, form labels (must pass >= 4.5:1) |
| `--ink-muted` | `#______` | Decorative captions, disabled text (never use for essential copy) |
| `--accent-primary` | `#______` | Primary CTA fill, active selection indicator |
| `--accent-primary-hover` | `#______` | Hover state for primary CTA |
| `--accent-on-primary` | `#______` | Text/icon color on `--accent-primary` (must pass >= 4.5:1) |
| `--accent-secondary` | `#______` | Secondary thematic accent (badges, highlights, progress segments) |
| `--border-default` | `#______` | Standard structural border (>= 3:1 against canvas if boundary carries meaning) |
| `--border-strong` | `#______` | Active/emphasized frame border |
| `--focus-ring` | `#______` | High-visibility keyboard `:focus-visible` indicator |
| `--status-danger` | `#______` | Validation error & destructive action |
| `--status-success` | `#______` | Confirmation & positive state |

### State Derivation Formula
- **Hover:** <Exact CSS transition/transform/fill rule>
- **Active / Pressed:** <Exact pressed feedback rule>
- **Focus (`:focus-visible`):** <e.g., `2px solid var(--focus-ring)` with `2px` offset; never `outline: none` without replacement>
- **Disabled:** <Exact muted/disabled styling>

---

## 3. Typography & Compositional Type System

Always map reference typefaces to real, loadable Google Fonts or bundled local web fonts.

- **Display / Headings (`--font-display`):** `<Font Name>`, `<fallback stack>`
- **Body & UI Controls (`--font-body`):** `<Font Name>`, `<fallback stack>`
- **Monospace / Micro-Labels (`--font-mono`):** `<Font Name>`, `<fallback stack>`
- **Special Typographic Mechanics Observed:** <e.g., 90° vertical margin titles, oversized specimen numerals, uppercase tracked kickers, italic serif emphasis—or "Standard horizontal hierarchy" if none>

| Tier | Size | Weight | Line Height | Tracking | Transform & Usage |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Hero Display** | `clamp(...)` | `...` | `1.05` | `...` | Hero hooks only |
| **H1** | `...` | `...` | `1.15` | `...` | Page titles |
| **H2** | `...` | `...` | `1.2` | `...` | Section headers |
| **H3** | `...` | `...` | `1.3` | `...` | Card titles |
| **Body** | `1rem` (`16px` min) | `400` | `1.55` | `0` | Paragraphs (max measure `65ch`) |
| **UI / Button** | `0.875rem` | `600` | `1.2` | `...` | Buttons, tabs, inputs |
| **Micro / Kicker** | `0.75rem` | `600` | `1.3` | `0.08em` | Captions, index markers, badges |

---

## 4. Signature Visual Motif Inventory & Asset Realization

Catalog **3–6 concrete non-UI visual elements** extracted directly from the reference images so pages never degrade into a color-only shell. Every motif planned here must be implemented in `src/components/motifs/` during Phase 2 and showcased in `/styleguide`.

### A. Planned Motif Components (`src/components/motifs/`)

| Motif Component | Category | Observed Visual Element | Realization Path | Placement & Mobile Behavior |
| :--- | :--- | :--- | :--- | :--- |
| `<BackdropMotif>` | Canvas & Spatial Field | <e.g., Fine grid / paper grain / starfield / dither> | CSS pattern / SVG `<pattern>` | Full canvas `z-0`, `aria-hidden="true"` |
| `<ChromeMotif>` | Structural & Editorial Chrome | <e.g., Overshooting hairlines / ruler ticks / torn divider / HUD bar> | CSS / Inline SVG | Section frames & dividers; simplifies cleanly below `768px` |
| `<GraphicMotif>` | Procedural / Geometric Vector | <e.g., Mathematical curve / orbital diagram / pixel emblem / stamp> | Procedural SVG (`var(--...)` tokens) | Hero & section accents; scales smoothly on mobile |
| `<FocalObjectMotif>` | Focal Object / Treated Media | <e.g., Engraved monochrome object / voxel prop / collage cutout> | Image Gen + `mix-blend-mode` OR SVG Duotone/Halftone Filter OR 3D Canvas *(never naive SVG path)* | Hero & key callouts; stacks cleanly on mobile |

### B. Focal Object Direction & Locked Art-Direction Prompt
- **Subject Mode (Confirm at Gate 1):** `<Literal from reference | Domain-Translated to user's website topic>`
- **Media Treatment Pipeline:** <Exact CSS/SVG filter, `mix-blend-mode`, clipping mask, or lighting treatment so all visual media look unified>
- **Locked Art-Direction Prompt (used only if generating external assets with user approval):**
  > `<Exact medium, rendering texture, color palette hex constraints, isolation background color, camera/angle, and negative prompt>`

---

## 5. Observed Reference UI Components

List the concrete interactive UI components visible directly in the user's reference images so Phase 2 reproduces their exact craft inside `src/components/ui/`:

1. **`<ComponentName>`:** <Exact visual anatomy, borders, typography, and interaction behavior observed in the reference>
2. **`<ComponentName>`:** <...>
3. **`<ComponentName>`:** <...>

---

## 6. Component Grammar (Derivation Rules for ALL Unseen Components)

Every new component built in Phase 2 or Phase 3 (Modals, Forms, Tables, Tabs, Toasts, Drawers, Pricing Cards) MUST obey these laws:

- **Container & Panel Law:** <Exact background token, border width/style/token, corner radius token `--radius-surface`, internal padding scale>
- **Elevation & Shadow Law:** <Exact `--shadow-surface` value>
- **Corner Radius Law:** <Exact `--radius-surface`, `--radius-control`, `--radius-badge` values>
- **Button Hierarchy Law:**
  - *Primary:* <Fill, text, border, radius, hover/active mechanics>
  - *Secondary:* <Fill, text, border, radius, hover/active mechanics>
  - *Ghost / Tertiary:* <Exact styling>
- **Form & Input Law:** <Visible label placement & font tier, input surface fill, border thickness, focus ring, inline error style>
- **Progress, Meter & Badge Law:** <Exact visual representation>
- **Iconography Law:** <Stroke weight, corner style, size (`16px`/`20px`), no emoji icons>
- **Motion Law:** <Duration, easing curve, transform/opacity only, `prefers-reduced-motion: reduce` fallback>

---

## 7. UX, Layout & Stack Guardrails
- **Detected Stack:** `<nextjs / react / html-tailwind / vue / ...>`
- **Responsive Reflow:** Mobile-first (`375px` up to `1440px`), zero horizontal overflow, minimum `44x44px` touch targets with `>= 8px` gap.
- **Stack & Accessibility Rules (from `ui-ux-pro-max`):**
  - <Key rule 1 — e.g., Modal `<dialog>` focus trap + Escape close + opener focus restore>
  - <Key rule 2 — e.g., Explicit `width`/`height` or `aspect-ratio` on media to prevent CLS>
  - <Key rule 3 — e.g., Stack-specific pattern>

---

## 8. Banned Patterns (Anti-Drift & Anti-Slop)

Write explicit bans using clear `"No ..."` phrasing so `scripts/audit_tokens.py` can enforce them automatically:

- No raw hex, `rgb()`, `hsl()`, or `oklch()` literals in component or page files (all colors must live in `design-tokens.css`).
- No default Tailwind palette classes (`bg-slate-*`, `text-gray-*`, `border-zinc-*`, `bg-indigo-*`, etc.).
- No color-only shell pages (every main page must render planned `src/components/motifs/` elements alongside `src/components/ui/`).
- No naive hand-drawn SVG `<path>` blobs for realistic, sculptural, or 3D focal objects.
- <Theme-specific ban 1 — e.g., No soft shadow / blur shadow utilities (`shadow-sm`, `shadow-md`, `shadow-lg`, `shadow-xl`)>
- <Theme-specific ban 2 — e.g., No glassmorphism or backdrop-blur>
- <Theme-specific ban 3 — e.g., No gradient backgrounds or multi-color SaaS text gradients>
- No emoji used as UI icons, placeholder-only form inputs, or generic AI filler copy.
```
