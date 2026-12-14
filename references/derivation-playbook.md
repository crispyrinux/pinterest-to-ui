# Component Derivation Playbook

Pinterest references usually show a hero and 2–3 showcase sections—rarely a login modal, form error state, data table, tab bar, or toast notification. When asked to build a component **not visible in the reference images**, never fall back to default framework UI (such as stock `shadcn` cards, rounded gray inputs, or blurred popovers). Derive every unseen component strictly from Section 6 (`Component Grammar`) of `DESIGN.md`.

---

## 1. Universal 5-Step Derivation Procedure

Before creating any unseen component in `src/components/ui/`:

1. **Map its Structural Role:** Is it a *Surface Container* (Modal, Drawer, Card, Popover, Accordion), an *Interactive Control* (Button, Tab, Pagination, Toggle, Select), a *Data Entry Field* (Input, Textarea, Checkbox, Radio), or a *Status Signal* (Badge, Toast, Progress, Skeleton)?
2. **Inherit Surface, Border & Shadow Exactly:** Apply the exact `--surface-*`, `--border-*`, `--radius-*`, and `--shadow-*` tokens required by that role. If cards use `2px solid` + `6px 6px 0` hard offset shadows, a Modal or Toast **must** use that same border and hard offset shadow (scaled up or down by one step—never swapped for a blurred `shadow-xl`).
3. **Inherit Typography Tiers:** Titles/headers use `--font-display` (or the designated H3/UI tier); labels/kickers/metadata use `--font-mono` or uppercase micro-tier; body/input values use `--font-body` at `>= 16px` on mobile inputs (prevents iOS auto-zoom).
4. **Apply the Theme's Active/Selected Signature:** Look at how the reference highlights an active item (e.g., red 3px frame + `▼` pointer, dark forest pill fill, `{BRACKET}` wrapper, or underlined serif italic) and reuse that exact mechanism for active Tabs, selected Table rows, checked Radio cards, and open Accordions.
5. **Verify Accessibility Without Breaking Character:** Keep native semantics (`<dialog>`, `<button>`, `<label htmlFor>`, `aria-invalid`, `:focus-visible`) while styling focus rings with `--focus-ring` matching the theme's corner radius and stroke style.

---

## 2. Component-by-Component Derivation Matrix Across Visual Archetypes

Use the column closest to your project's `DESIGN.md` archetype as a structural guide (always defer to the project's exact tokens):

### A. Modal / Dialog / Drawer
| Archetype | Container Chrome | Backdrop | Close Control |
| :--- | :--- | :--- | :--- |
| **Retro Arcade / Hard-Shadow** | `--surface-elevated` panel, `2px–3px solid` dark border, hard offset shadow `8px 8px 0`, optional top title strip with pixel title | Solid dark scrim (`rgba` token) or subtle dither/grid overlay, **no** `backdrop-blur` | Square pixel-bordered `[X]` button in top-right with pressed offset state |
| **Editorial / Tactile Paper** | Warm paper `--surface-elevated`, hairline `1px solid` border, `0px–4px` radius, generous editorial padding (`32px–48px`) | Warm charcoal translucent scrim (`40%` opacity), subtle fade | Minimal circular outline `(×)` button matching `(→)` card buttons |
| **Dark Terminal / Pixel Grid** | Sharp `0px` dark panel (`--surface-elevated`), `1px solid` grid/accent border, optional corner crosshair ticks | Dark vignette scrim `75%` opacity | Monospace `[ESC / CLOSE]` text button in header |
| **Playful Voxel / Soft Modern** | Clean `--surface-elevated` rounded card (`16px–20px`), soft warm border, subtle layered shadow | Soft dimmed scrim | Rounded circular icon button (`44x44px` tap area) |

### B. Forms, Inputs, Selects & Validation
| Element | Derivation Rule |
| :--- | :--- |
| **Field Label** | Always visible above input. Use the theme's micro/UI label tier (e.g., uppercase `--font-mono` for Retro/Terminal; tracked small-caps sans for Editorial; medium sans for Modern). |
| **Text Input / Select** | Surface must contrast clearly (`>= 3:1` border against parent). Radius `--radius-control`. Minimum height `44px`, font-size `>= 16px` on mobile. Never use bottom-border-only unless explicitly shown in the reference. |
| **Checkbox / Radio** | Match `--radius-control` (`0px` square with pixel/terminal checkmark `[x]` for Terminal/Retro; crisp circle/square with solid ink fill for Editorial). |
| **Validation Error** | Border switches to `--status-danger`; error message sits directly below the field (`aria-describedby`) with an icon + text (never color alone). |

### C. Tabs, Filters & Segmented Controls
- **Do not** drop in a generic gray pill bar (`bg-gray-100 p-1 rounded-lg`) unless the reference uses soft modern pills.
- **Retro / Hard-Shadow:** Connected folder tabs with `2px` borders, or standalone buttons where the active tab gets `--border-strong` + `--accent-primary` fill and pressed offset.
- **Editorial:** Horizontal list with generous spacing; active tab uses serif italic or a crisp `2px` bottom rule in `--accent-primary`; OR compact hairline pills filled with dark ink when active.
- **Terminal / Brutalist:** Sharp bordered cells sharing `1px` grid lines; active cell inverts (`--accent-primary` background, dark ink) or wraps label in `{ACTIVE}`.

### D. Data Tables & Pricing / Comparison Grids
- **Wrapper:** Uses `--surface-card` + `--border-default` + `--radius-surface`.
- **Header Row:** Uses the micro/kicker typography tier (`--font-mono` or tracked uppercase) on `--surface-muted` with a crisp bottom border.
- **Row Hover / Highlighted Tier:** Uses the theme's exact active-card indicator (e.g., `--border-strong` callout frame + top badge for featured pricing tier).
- **Mobile Reflow:** Wrap wide tables in a focusable horizontal scroll container with scroll cue OR collapse rows into stacked `Card` primitives below `640px`.

### E. Toasts, Alerts & Empty / Loading States
- **Toast / Alert:** Built as a mini `Card` following the exact Container & Shadow Law, accented on the leading edge (e.g., `4px` solid bar in `--status-success` / `--status-danger`) plus a matching stroke/pixel icon.
- **Loading / Skeleton:** Avoid generic shimmering gray bars if they clash with the theme:
  - *Retro / Terminal:* Segmented block progress bar (`PixelProgressBar`) or blinking block cursor `█` (disabled under `prefers-reduced-motion`).
  - *Editorial / Warm:* Subtle warm `--surface-muted` placeholder blocks matching exact media aspect ratios.

---

## 3. Pre-Integration Gate for Every New Component

Before importing a newly derived component into a page:
1. Place it inside `src/components/ui/` (never inline one-off styled markup inside a page file).
2. Add its default, hover/active, focus, and error/disabled variants to `/styleguide`.
3. Check that zero raw hex codes or default Tailwind color/shadow utilities appear in the component file.
