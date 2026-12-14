# `DESIGN.md` Specification Template

Use this 8-section structure when generating a project's `DESIGN.md` in Phase 1. Keep every rule concrete and falsifiable—write exact hex codes, pixel/rem values, CSS properties, and font names rather than vague adjectives.

---

```markdown
# DESIGN.md — <Project Name>

## 1. Visual Theme & Atmosphere
- **Archetype / Reference Identity:** <e.g., Warm 8-Bit Arcade Collector, Tactile Editorial Torn-Paper, Dark Pixel Terminal, Voxel Daylight Studio>
- **Emotional Tone & Audience:** <1–2 sentences on who uses this and how the interface should feel>
- **Spatial Rhythm & Density:** <Spacious editorial / Balanced marketing / Dense HUD or dashboard, plus container max-width and section padding>
- **Lighting & Materiality:** <Matte paper grain / Crisp flat ink / CRT dark grid / Soft daylight elevation>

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
- **Hover:** <e.g., Shift surface lightness by -4% or translate element `-2px, -2px` while growing offset shadow by `+2px`>
- **Active / Pressed:** <e.g., Translate `+2px, +2px` and collapse offset shadow to `2px 2px 0`>
- **Focus (`:focus-visible`):** <e.g., `2px solid var(--focus-ring)` with `2px` offset; never `outline: none` without replacement>
- **Disabled:** <e.g., Opacity `0.55`, cursor `not-allowed`, flat zero-offset shadow, dashed or muted border>

---

## 3. Typography System

Always map reference typefaces to real, loadable Google Fonts or bundled local web fonts.

- **Display / Headings (`--font-display`):** `<Font Name>`, `<fallback stack>`
  - Character: <e.g., Wide 8-bit pixel uppercase / High-contrast editorial serif / Geometric grotesque>
- **Body & UI Controls (`--font-body`):** `<Font Name>`, `<fallback stack>`
- **Monospace / Micro-Labels (`--font-mono`):** `<Font Name>`, `<fallback stack>`

| Tier | Size | Weight | Line Height | Tracking | Transform & Usage |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Hero Display** | `clamp(...)` | `700` | `1.05` | `...` | Hero hooks only |
| **H1** | `...` | `...` | `1.15` | `...` | Page titles |
| **H2** | `...` | `...` | `1.2` | `...` | Section headers |
| **H3** | `...` | `...` | `1.3` | `...` | Card titles |
| **Body** | `1rem` (`16px` min) | `400` | `1.55` | `0` | Paragraphs (max measure `65ch`) |
| **UI / Button** | `0.875rem` | `600` | `1.2` | `...` | Buttons, tabs, inputs |
| **Micro / Kicker** | `0.75rem` | `600` | `1.3` | `0.08em` | Uppercase kickers, HUD stats, badges |

---

## 4. Surface, Texture & Signature Assets Strategy

Separate what is achieved purely in code from bespoke visual media so components never feel barren.

### A. Code-Native Surfaces & Effects (CSS / Inline SVG)
- **Canvas Backdrop:** <e.g., Subtle SVG FractalNoise paper grain at `0.04` opacity, or `24px` CSS linear-gradient coordinate grid>
- **Section Dividers / Edges:** <e.g., Jagged SVG torn-paper mask, 2px solid rule, pixel staircase divider>
- **Custom Framing / Chrome:** <e.g., Window title bar with 3 pixel dots, bracketed `{LABEL}` wrappers, stamped circular SVG badge>

### B. External / Generated Media Strategy
- **Media Type:** <e.g., 16-bit pixel sprites, warm editorial travel photography, isometric voxel renders>
- **Image Treatment:** <e.g., Uncropped masonry, sharp `0px` square crop, tilted `-2deg` framed snapshot, subtle warm duotone>
- **Locked Art-Direction Prompt (for generating matching assets when authorized):**
  > `<Exact style, medium, color palette constraint, lighting, background treatment, and negative prompt so every new asset looks cut from the same world>`

---

## 5. Observed Reference Components

List the concrete UI patterns visible directly in the user's reference images so Phase 2 reproduces their exact craft:

1. **`<ComponentName>`:** <Exact visual anatomy, borders, typography, and interaction behavior observed in the reference>
2. **`<ComponentName>`:** <...>
3. **`<ComponentName>`:** <...>

---

## 6. Component Grammar (Derivation Rules for ALL Unseen Components)

Every new component built in Phase 2 or Phase 3 (Modals, Forms, Tables, Tabs, Toasts, Drawers, Pricing Cards) MUST obey these laws:

- **Container & Panel Law:** <Exact background token, border width/style/token, corner radius token `--radius-surface`, internal padding scale>
- **Elevation & Shadow Law:** <Exact `--shadow-surface` value—e.g., crisp `6px 6px 0 var(--border-default)` with zero blur, OR flat border-only `0` shadow>
- **Corner Radius Law:** <Exact `--radius-surface`, `--radius-control`, `--radius-badge` values; never mix incompatible radii>
- **Button Hierarchy Law:**
  - *Primary:* <Fill, text, border, radius, hover/active mechanics>
  - *Secondary:* <Fill, text, border, radius, hover/active mechanics>
  - *Ghost / Tertiary:* <e.g., Underlined link with trailing arrow `→`, or bracketed `{ACTION}`>
- **Form & Input Law:** <Visible label placement & font tier, input surface fill, border thickness, focus ring, inline error banner/message style>
- **Progress, Meter & Badge Law:** <e.g., Segmented rectangular blocks vs. hairline bar; pill stamp vs. sharp tag>
- **Iconography Law:** <Stroke weight, corner style (pixel/sharp/rounded), size (`16px`/`20px`), no emoji icons>
- **Motion Law:** <Duration, easing curve, what animates (transform/opacity only), `prefers-reduced-motion: reduce` fallback>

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
- <Theme-specific ban 1 — e.g., No soft shadow / blur shadow utilities (`shadow-sm`, `shadow-md`, `shadow-lg`, `shadow-xl`)>
- <Theme-specific ban 2 — e.g., No glassmorphism or backdrop-blur>
- <Theme-specific ban 3 — e.g., No gradient backgrounds or multi-color SaaS text gradients>
- <Theme-specific ban 4 — e.g., No pill / rounded-full buttons (if sharp/brutalist) OR no sharp unrounded buttons (if pill-based)>
- No emoji used as UI icons, placeholder-only form inputs, or generic AI filler copy.
```
