# Example Only — Specificity Calibration Anchor

> Do **not** copy this retro arcade theme or its motifs into user projects unless their references actually depict it. Read this file only to see the level of concrete precision expected in `DESIGN.md`.

---

# DESIGN.md — Shop 8-Bit (Retro Console Restorer)

## 1. Visual Theme & Atmosphere
- **Archetype / Reference Identity:** Warm 8-Bit Cartridge & Arcade Collector Print
- **Emotional Tone & Audience:** Nostalgic yet trustworthy hardware restoration workshop for retro console collectors; playful arcade framing paired with clean, readable editorial storytelling.
- **Spatial Rhythm & Density:** Framed window cards (`max-width: 1080px`) stacked vertically with `40px` breathing room over a textured cream canvas; `28px–36px` internal card padding so chunky pixel display headers never crowd body copy.
- **Lighting & Materiality:** Flat tactile print on warm cream cardstock with crisp `2px` dark espresso ink outlines and zero-blur hard offset shadows.

---

## 2. Color Tokens & State Derivation

| Token | Hex | Role & Usage Rules |
| :--- | :--- | :--- |
| `--surface-canvas` | `#F8F4E6` | Page canvas with faint binary/grid watermark |
| `--surface-card` | `#EFEAD6` | Standard framed content window |
| `--surface-elevated` | `#FCD757` | Featured timeline window, modal header, callout panel |
| `--surface-muted` | `#E3DCC4` | Inset quote boxes, unselected filter tracks, table headers |
| `--ink-primary` | `#231C18` | Headlines, body text, primary icons (`14.1:1` on canvas, `12.8:1` on card) |
| `--ink-secondary` | `#4D4039` | Captions, timeline years, form helper copy (`8.2:1` on canvas) |
| `--ink-muted` | `#6E5E55` | Disabled labels and decorative HUD separators |
| `--accent-primary` | `#D62828` | Primary CTA fill, active character-select frame, HUD heart fill |
| `--accent-primary-hover` | `#B51F1F` | Primary CTA hover fill |
| `--accent-on-primary` | `#FFFDF7` | White-cream label on `--accent-primary` (`5.6:1` contrast) |
| `--accent-secondary` | `#1B7FB3` | Segmented pixel progress blocks and active info badges |
| `--border-default` | `#2C2420` | Universal `2px` structural window & control border (`12.4:1` on canvas) |
| `--border-strong` | `#D62828` | `3px` selected card frame |
| `--focus-ring` | `#1B7FB3` | `2px` solid keyboard `:focus-visible` outline (`2px` offset) |
| `--status-danger` | `#C1121F` | Form validation error border & badge |
| `--status-success` | `#2A7F4F` | Stock-verified badge & confirmation toast |

### State Derivation Formula
- **Hover:** Translate interactive control `-2px, -2px` and expand shadow from `4px 4px 0 var(--border-default)` to `6px 6px 0 var(--border-default)` over `120ms`.
- **Active / Pressed:** Translate `+2px, +2px` and collapse shadow to `1px 1px 0 var(--border-default)`.
- **Selected Card State:** Apply `3px solid var(--border-strong)`, render a centered `8px` downward pixel triangle `▼` above the top border, and switch footer nameplate fill to `var(--accent-primary)` with `var(--accent-on-primary)` label.
- **Focus (`:focus-visible`):** `2px solid var(--focus-ring)` with `outline-offset: 2px`.
- **Disabled:** `opacity: 0.55`, `box-shadow: none`, `cursor: not-allowed`.

---

## 3. Typography & Compositional Type System

- **Display / Headings (`--font-display`):** `"Press Start 2P"`, monospace
- **Body & UI Controls (`--font-body`):** `"IBM Plex Mono"`, ui-monospace, monospace
- **Monospace / Micro-Labels (`--font-mono`):** `"IBM Plex Mono"`, ui-monospace, monospace
- **Special Typographic Mechanics Observed:** All-caps pixel display headers anchored inside framed windows, paired with horizontal HUD stat readouts (`LEVEL 5`, `SCORE: 6357`) aligned to outer edges.

| Tier | Size | Weight | Line Height | Tracking | Transform & Usage |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Hero Display** | `clamp(2rem, 5vw, 3.75rem)` | `400` | `1.15` | `0.02em` | Uppercase hero statement (`RETRO FOREVER`) |
| **H1** | `clamp(1.5rem, 3.2vw, 2.25rem)` | `400` | `1.2` | `0.02em` | Uppercase section windows (`RESTORER`) |
| **H2** | `clamp(1.125rem, 2.2vw, 1.5rem)` | `400` | `1.3` | `0.01em` | Window headers (`THREE REASONS TO TRUST`) |
| **H3** | `1.125rem` | `700` | `1.35` | `0.03em` | `--font-body` uppercase subheadings (`WE ARE COLLECTORS`) |
| **Body** | `1rem` (`16px`) | `400` | `1.6` | `0` | Narrative copy (max `60ch`) |
| **UI / Button** | `0.875rem` | `600` | `1.2` | `0.04em` | Uppercase buttons, tabs, form labels |
| **Micro / HUD** | `0.75rem` | `600` | `1.3` | `0.06em` | Top HUD stats (`LEVEL 5`, `SCORE: 6357`), timeline ticks |

---

## 4. Signature Visual Motif Inventory & Asset Realization

### A. Planned Motif Components (`src/components/motifs/`)

| Motif Component | Category | Observed Visual Element | Realization Path | Placement & Mobile Behavior |
| :--- | :--- | :--- | :--- | :--- |
| `BinaryWatermarkCanvas` | Canvas & Spatial Field | Faint repeating `01001` monospace matrix over cream cardstock | Inline SVG `<pattern>` (`0.045` opacity) | Full page background `z-0`, `aria-hidden="true"` |
| `PixelStaircaseTrim` | Structural & Editorial Chrome | Stepped yellow/cream 8-bit pixel staircase edge along card footers | Procedural SVG (`shape-rendering="crispEdges"`) | Footer band of featured windows; clips cleanly on mobile |
| `PixelHeartCluster` | Procedural / Geometric Vector | Crisp 3-heart arcade life indicator (filled crimson / muted empty) | Procedural grid-aligned SVG using `var(--accent-primary)` | Top HUD bar & featured callouts |
| `MarginArcadeSprite` | Focal Object / Treated Media | 16-bit pixel-art console/arcade sprites floating in outer margins | Approved generated sprites (`image-rendering: pixelated`) + transparent PNG *(never naive bezier SVG)* | Outer margins `>= 1024px`; compact inline badge on mobile |

### B. Focal Object Direction & Locked Art-Direction Prompt
- **Subject Mode (Confirmed at Gate 1):** Domain-Translated — workshop console hardware sprites (cartridge, controller, soldering iron, coin) in the exact 16-bit arcade pixel style of the reference.
- **Media Treatment Pipeline:** Workshop photography uses warm contrast framing inside `8px` rounded borders (`2px solid var(--border-default)`); sprites render with `image-rendering: pixelated` and zero anti-aliased blur.
- **Locked Art-Direction Prompt (used only if generating external sprites with user approval):**
  > `16-bit SNES era pixel art sprite of <subject>, crisp 1px dark espresso outline (#231C18), limited warm palette (gold #FCD757, crimson #D62828, steel gray, teal #1B7FB3), isolated on flat solid background, no anti-aliased blur, no neon cyberpunk glow.`

---

## 5. Observed Reference UI Components

1. **`ArcadeHudBar`:** Full-width slim top bar (`2px` border, `8px` radius, `4px 4px 0` shadow) displaying `PixelHeartCluster` on left, section title (`ABOUT US`), `LEVEL` counter, and `SCORE` readout on right.
2. **`RetroWindow`:** Main framed section card (`--surface-card` or `--surface-elevated`) with `10px` radius and `6px 6px 0` hard offset shadow.
3. **`SegmentedTimeline`:** Horizontal bordered track filled with discrete `8px` rectangular blue pixel blocks (`--accent-secondary`), circular `<` / `>` step buttons, and clickable year markers (`2014`–`2025`).
4. **`CharacterSelectGrid`:** 5-column portrait roster cards on warm gold fill; active card gains `3px` crimson border, bottom crimson nameplate banner, and overhead `▼` selector arrow.

---

## 6. Component Grammar (Derivation Rules for ALL Unseen Components)

- **Container & Panel Law:** All new containers (Modals, Drawers, Dropdowns, Pricing Cards, Cart Summary) use `--surface-card` (or `--surface-elevated` for focal callouts), `2px solid var(--border-default)`, `border-radius: var(--radius-surface)` (`10px`), and `box-shadow: var(--shadow-surface)`.
- **Elevation & Shadow Law:** Hard `0px`-blur offset shadows only (`6px 6px 0` for windows/modals, `4px 4px 0` for controls, `0` for inset wells).
- **Button Hierarchy Law:**
  - *Primary:* `--accent-primary` fill, `--accent-on-primary` uppercase `--font-body` bold text, `2px solid var(--border-default)`, `6px` radius, `4px 4px 0` shadow, physical press shift on `:active`.
  - *Secondary:* `--surface-card` fill, `--ink-primary` text, `2px solid var(--border-default)`, `4px 4px 0` shadow.
  - *Icon / Carousel Stepper:* `36px–44px` circular or `6px`-rounded button with `1.5px` border and crisp pixel triangle arrow.
- **Form & Input Law:** Visible uppercase `--font-mono` label above field; input uses `#FFFDF7` high-clarity paper fill, `2px solid var(--border-default)`, `6px` radius, `min-height: 44px`, `16px` font size, zero shadow; error state switches border to `--status-danger` and renders a framed crimson micro-banner underneath.
- **Progress, Meter & Badge Law:** Every progress bar, stock meter, or rating bar uses segmented `8px` rectangular blocks—never smooth rounded pills.
- **Iconography Law:** Pixel-aligned (`crispEdges`) SVG icons or `2px` bold geometric strokes; zero emoji icons.
- **Motion Law:** Snappy `120ms–180ms` `cubic-bezier(0.2, 0, 0, 1)` transform shifts only; disabled under `prefers-reduced-motion: reduce`.

---

## 7. UX, Layout & Stack Guardrails
- **Detected Stack:** `nextjs`
- **Responsive Reflow:** Hide decorative outer-margin pixel sprites below `1024px` so windows use full mobile width (`16px` gutter); collapse `CharacterSelectGrid` from 5 columns (`desktop`) → 3 (`tablet`) → 2 (`mobile`) with `44x44px` tap targets.
- **Accessibility Rules:** Native `<dialog>` for modals with focus trap and Escape close; `aria-current="true"` on active timeline year and selected restorer card.

---

## 8. Banned Patterns (Anti-Drift & Anti-Slop)

- No raw hex, `rgb()`, `hsl()`, or `oklch()` literals outside `design-tokens.css`.
- No default Tailwind palette classes (`bg-slate-*`, `text-gray-*`, `bg-indigo-*`, `border-gray-*`).
- No color-only shell pages (every main page must compose `src/components/motifs/` elements alongside `src/components/ui/`).
- No naive hand-drawn bezier SVG paths for 16-bit sprites or hardware props.
- No soft shadow or blur shadow utilities (`shadow-sm`, `shadow-md`, `shadow-lg`, `shadow-xl`, `shadow-2xl`).
- No glassmorphism or backdrop-blur utilities.
- No gradient backgrounds or neon cyberpunk glow effects.
- No pill / rounded-full primary buttons (keep `6px` control radius; circular shape is reserved strictly for small `<` `>` arrow steppers).
- No emoji used as UI icons or placeholder-only form fields.
