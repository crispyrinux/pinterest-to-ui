# Live `/styleguide` Blueprint (Phase 2 Contract)

Before building full product pages, create a live interactive styleguide route (`/styleguide` in Next.js/React/Vue/Astro/Svelte, or `styleguide.html` in static HTML projects) powered **directly by the real components in `src/components/ui/`, `src/components/motifs/`, and `design-tokens.css`**.

A sparse demo with two buttons is not sufficient. The `/styleguide` page must render all **7 blocks** below so the user can approve both the UI component kit and the signature visual elements at **Gate 2**.

---

## Required 7 Blocks

### 1. Theme Header & Atmosphere Banner
- Project name, archetype title from `DESIGN.md`, and a 1-sentence summary of the visual direction.
- Rendered directly on the real `--surface-canvas` wrapped with the project's canvas backdrop motif (grain, grid, halftone, starfield, etc.) so surface materiality is immediately visible.

### 2. Semantic Color Swatches & Contrast Proof
- Grid of swatches for `--surface-*`, `--ink-*`, `--accent-*`, `--border-*`, and `--status-*`.
- Each swatch renders using `var(--token-name)` and displays the token variable name, resolved hex string *(mark static label text with `audit-ignore` if displaying raw hex strings)*, and intended role.
- Include sample `Primary Ink` and `Secondary Ink` text directly inside the `Canvas`, `Card`, `Elevated`, and `Primary Accent` swatches to prove readability visually.

### 3. Typography & Compositional Type Specimen
- Live rendered specimens of:
  - **Hero Display** (`--font-display`)
  - **H1, H2, H3**
  - **Body Paragraph** (`--font-body`, constrained to `60–65ch` to show real reading rhythm)
  - **UI Label & Micro/Kicker** (`--font-mono` or uppercase tier)
  - Any special compositional typography observed in the reference (e.g., rotated vertical margin titles, oversized numerals, tracked metadata columns).

### 4. Surface, Border & Elevation Mechanics
- Side-by-side specimens demonstrating:
  - Default `Surface / Card` (`--surface-card` + `--shadow-surface`)
  - `Elevated / Highlighted Window` (`--surface-elevated`)
  - `Active / Selected Frame` (`--border-strong` + theme selection indicator)

### 5. Signature Motifs & Visual Elements Gallery (`src/components/motifs/`)
Showcase **every** non-UI visual element cataloged in `DESIGN.md` Section 4 as live, rendered components—never skip this block:
- **Canvas & Spatial Field:** Background grid, paper grain, dot matrix, or atmospheric texture swatch.
- **Structural & Editorial Chrome:** Custom dividers, overshooting hairlines, ruler borders, margin rails, registration crosshairs, figure index tags, stamps, or HUD bars observed in the references.
- **Procedural / Geometric Vector Graphics:** Live SVG/Canvas diagrams, curves, emblems, or pixel ornaments driven by CSS tokens.
- **Focal Objects & Treated Media:** Live specimens of generated assets (with `mix-blend-mode` canvas integration), CSS/SVG duotone/halftone-filtered media wrappers, or interactive 3D/Canvas hero props—proving zero crude hand-drawn SVG blobs.

### 6. Interactive Component Kit Matrix (`src/components/ui/`)
Render real, interactive instances (not static mockups) of both **Observed Reference UI Components** and **Derived Core Primitives**:
- **Buttons:** Primary, Secondary, Ghost/Tertiary across Default, Hover, Active/Pressed, Focus-visible, and Disabled states.
- **Form Controls:** Text Input (default, focused, validation error with helper message), Select/Dropdown, Checkbox/Radio, and Toggle/Filter controls.
- **Badges, Tags & Progress/Meters:** Thematic badges plus progress/rating/timeline indicator matching the reference grammar.
- **Overlay Trigger:** An interactive button that opens a real **Modal / Dialog** (`<dialog>` or accessible modal primitive) demonstrating focus trap, Escape close, and themed chrome.
- **Observed Reference Specials:** Every custom interactive component cataloged in `DESIGN.md` Section 5.

### 7. Mini-Section Composition Test (UI + Motifs Combined)
- Assemble **one realistic hero or feature section** combining heading, body copy, primary/secondary CTAs, UI cards, **and at least 2 signature motifs from `src/components/motifs/`** together.
- Purpose: individual tokens and isolated ornaments can look fine alone yet clash in hierarchy, density, or overlap when combined. This mini-composition validates real-world balance before Phase 3 scales to full pages.
