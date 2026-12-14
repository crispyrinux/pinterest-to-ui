# Live `/styleguide` Blueprint (Phase 2 Contract)

Before building full product pages, create a live interactive styleguide route (`/styleguide` in Next.js/React/Vue/Astro/Svelte, or `styleguide.html` in static HTML projects) powered **directly by the real components in `src/components/ui/` and `design-tokens.css`**.

A sparse demo with two buttons is not sufficient. The `/styleguide` page must render all **6 blocks** below so the user can approve the complete visual language at **Gate 2**.

---

## Required 6 Blocks

### 1. Theme Header & Atmosphere Banner
- Project name, archetype title from `DESIGN.md`, and a 1-sentence summary of the visual direction.
- Rendered directly on the real `--surface-canvas` including any code-native backdrop texture (paper grain, pixel grid, subtle halftone, etc.) so surface materiality is immediately visible.

### 2. Semantic Color Swatches & Contrast Proof
- Grid of swatches for `--surface-*`, `--ink-*`, `--accent-*`, `--border-*`, and `--status-*`.
- Each swatch renders using `var(--token-name)` and displays the token variable name, resolved hex string *(mark static label text with `audit-ignore` if displaying raw hex strings)*, and intended role.
- Include sample `Primary Ink` and `Secondary Ink` text directly inside the `Canvas`, `Card`, `Elevated`, and `Primary Accent` swatches to prove readability visually.

### 3. Typography Scale & Pairing Specimen
- Live rendered specimens of:
  - **Hero Display** (`--font-display`)
  - **H1, H2, H3**
  - **Body Paragraph** (`--font-body`, constrained to `60–65ch` to show real reading rhythm)
  - **UI Label & Micro/Kicker** (`--font-mono` or uppercase tier)

### 4. Surface, Border, Shadow & Asset Mechanics
- Side-by-side cards demonstrating:
  - Default `Surface / Card` (`--surface-card` + `--shadow-surface`)
  - `Elevated / Highlighted Window` (`--surface-elevated`)
  - `Active / Selected Frame` (`--border-strong` + theme selection indicator)
  - Any **Code-Native Signature Elements** (e.g., SVG torn-paper edge divider, arcade HUD bar, pixel corner brackets, circular stamp emblem).

### 5. Interactive Component Kit Matrix (`src/components/ui/`)
Render real, interactive instances (not static mockups) of both **Observed Reference Components** and **Derived Core Primitives**:
- **Buttons:** Primary, Secondary, Ghost/Tertiary across Default, Hover, Active/Pressed, Focus-visible, and Disabled states.
- **Form Controls:** Text Input (default, focused, validation error with helper message), Select/Dropdown, Checkbox/Radio, and Toggle/Filter pills.
- **Badges, Tags & Progress/Meters:** Thematic badges plus progress/rating/timeline indicator matching the reference grammar.
- **Overlay Trigger:** An interactive button that opens a real **Modal / Dialog** (`<dialog>` or accessible modal primitive) demonstrating focus trap, Escape close, and themed chrome.
- **Observed Reference Specials:** Every custom component cataloged in `DESIGN.md` Section 5.

### 6. Mini-Section Composition Test
- Assemble **one realistic hero or feature section** combining heading, body copy, media frame, primary/secondary CTAs, and 2–3 cards/badges together.
- Purpose: individual tokens can look fine in isolation yet clash in density or hierarchy when combined. This mini-composition validates proportions before Phase 3 scales to full pages.
