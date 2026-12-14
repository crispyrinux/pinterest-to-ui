---
name: pinterest-to-ui
description: >-
  Translates visual reference images (Pinterest boards, moodboards, UI screenshots)
  into a cohesive, non-generic website UI and reusable component kit. Use whenever
  the user supplies visual theme references, asks to build a themed website from
  inspiration images, wants a DESIGN.md + live /styleguide workflow, or asks to add
  new UI components that strictly match an existing custom theme.
---

# Pinterest / Visual Reference to UI System (`pinterest-to-ui`)

Build distinctive, cohesive interfaces from visual references without losing UX rigor or drifting back to generic framework defaults when new components are added later.

## Authority Split (Strict Hierarchy)

1. **Visual Reference Images own AESTHETICS** — color palette, surface textures, typography character, border/radius/shadow geometry, signature visual assets, micro-interaction mood, and banned style patterns.
2. **`ui-ux-pro-max` (when detected) owns UX & STACK ENGINEERING** — ergonomics, navigation, form validation, accessibility mechanics, data charts, and framework implementation patterns. Never let its `--design-system` color/style output overwrite visual references.
3. **Accessibility & Readability Guardrail** — body copy contrast (WCAG AA 4.5:1) and interactive boundaries (3:1) must hold. When a reference image uses low-contrast body text, minimally nudge lightness to pass contrast while keeping the exact hue and atmosphere.
4. **Fallback Mode** — only when no reference images exist (neither uploaded in chat nor in `refs/`) AND no `DESIGN.md` exists, delegate aesthetic generation to `ui-ux-pro-max --design-system` (see [uix-pro-max-bridge.md](./references/uix-pro-max-bridge.md)).

---

## Workflow (5 Phases with 2 Mandatory User Gates)

### Phase 0 — Intake, Discovery & Coherence Check

1. Resolve [inspect_refs.py](./scripts/inspect_refs.py) relative to this `SKILL.md` directory and run it against the target project root:
   ```bash
   python "<skill-dir>/scripts/inspect_refs.py" --project-dir "<project-root>"
   ```
   *(If `python` is unavailable, try `python3` or `py -3`. If the user uploaded images directly in chat instead of placing them in `refs/`, inspect the uploaded images directly and still run `inspect_refs.py` to detect stack, existing design files, and `ui-ux-pro-max`.)*
2. **Overwrite Protection:** If `DESIGN.md` or `design-tokens.css` already exists:
   - Read it first. If the user is adding a page or component to an existing project, **skip Phases 1–2** and jump straight to **Phase 3**.
   - Never overwrite an existing `DESIGN.md` or `design-tokens.css` without explicit user permission.
3. **Theme Coherence Check:** Inspect every reference image. If the images pull in incompatible visual directions (for example, 8-bit retro arcade mixed with minimalist editorial torn-paper), **stop immediately and ask the user** which direction is primary (or which specific trait to borrow from each) before proceeding.

---

### Phase 1 — Visual DNA Extraction & Design Contract

Read [design-md-template.md](./references/design-md-template.md), [uix-pro-max-bridge.md](./references/uix-pro-max-bridge.md), and [tokens-template.css](./resources/tokens-template.css). Skim [retro-arcade-design.example.md](./examples/retro-arcade-design.example.md) once to calibrate specificity (never copy its theme; match its precision).

1. **Deconstruct the Reference Images into 5 Concrete Blocks:**
   - **Color Story & Surfaces:** Exact hex values for canvas, card/elevated surfaces, primary/muted ink, borders, and accents, plus state derivation rules (hover, active, focus, disabled).
   - **Typography Pairing:** Display/heading, body, and mono/label fonts mapped to real loadable web fonts (Google Fonts or local fonts) with explicit size, weight, tracking, and line-height rules.
   - **Observed Component Inventory:** Every concrete UI pattern visible in the reference images (e.g., HUD status bar, segmented pixel progress bar, torn-paper divider, bracketed terminal CTA, circular arrow button).
   - **Signature Assets Strategy:** Explicitly split visual character into:
     - *Code-Native Surfaces & Graphics* (CSS/SVG noise, grids, dithering, clip-path masks, hard offset shadows, custom SVG icons/frames).
     - *External / Generated Media* (illustrations, sprites, photography) with a **locked art-direction prompt** so any generated or sourced asset shares the exact medium, palette, and lighting. Ask user approval before generating or downloading heavy assets.
   - **Component Grammar (Derivation Rules) & Banned Patterns:** Define the construction laws for **any future component not shown in the references** (container anatomy, border/radius law, shadow/elevation law, interactive state mechanics, form controls, feedback badges, motion), followed by explicit **Banned Patterns** (e.g., no blurred drop shadows, no default Tailwind gray/indigo classes, no glassmorphism).
2. **Run Selective `ui-ux-pro-max` Queries (if detected by `inspect_refs.py`):**
   - Query `--domain ux` (and `--domain landing`, `--domain chart`, `--domain google-fonts`, `--domain icons`, or `--domain gsap` only when relevant) plus `--stack <detected-stack>` following [uix-pro-max-bridge.md](./references/uix-pro-max-bridge.md).
   - Merge only UX, accessibility, layout structure, and stack rules into `DESIGN.md`. Discard any aesthetic suggestion that contradicts the visual reference.
3. **Write Deliverables:**
   - Create `DESIGN.md` at the project root using [design-md-template.md](./references/design-md-template.md).
   - Create `design-tokens.css` (in the project's stylesheet folder or root) using the variable naming schema in [tokens-template.css](./resources/tokens-template.css).
4. **GATE 1 (Mandatory User Approval):**
   - Present a concise summary of `DESIGN.md` (theme direction, palette, font pairing, asset strategy, and key component grammar rules) and **wait for user approval** before building components.

---

### Phase 2 — Component Kit First & Live `/styleguide`

Do **not** build full product pages yet. Read [styleguide-blueprint.md](./resources/styleguide-blueprint.md) and [derivation-playbook.md](./references/derivation-playbook.md).

1. **Build Reusable UI Primitives (`src/components/ui/` or stack equivalent):**
   - Implement the **Observed Reference Components** identified in Phase 1.
   - Implement the **Derived Core Primitives** (`Button`, `Card`/`Surface`, `Input`/`Select`/`Field`, `Badge`/`Progress`, `Modal`/`Dialog`, `Header`/`Nav`) strictly from the `Component Grammar` and semantic tokens in `design-tokens.css`.
2. **Build the Interactive `/styleguide` Page (`styleguide.html` for static projects):**
   - Render all 6 sections specified in [styleguide-blueprint.md](./resources/styleguide-blueprint.md), including interactive hover/active/focus/disabled/error states and one mini-composition section.
3. **GATE 2 (Mandatory Visual Review):**
   - Tell the user how to view `/styleguide` (or preview it in the browser if available) and **wait for user sign-off** on the look and feel before assembling full pages.

---

### Phase 3 — Page Assembly & New Component Protocol

1. **Compose Pages Exclusively from the Kit & Tokens:**
   - Every page section must consume `src/components/ui/` primitives and `var(--...)` / mapped theme tokens from `design-tokens.css`.
   - Never introduce raw hex values, default framework gray/blue palettes (`bg-slate-*`, `text-gray-*`, `bg-blue-*`), or unapproved border-radius/shadow utilities inside page files.
2. **Mandatory Protocol When a New Component Is Needed** (e.g., Pricing Table, Tabs, Accordion, Toast, Drawer, Data Table, Checkout Form):
   - Re-read `Component Grammar` & `Banned Patterns` in `DESIGN.md` plus the matching recipe in [derivation-playbook.md](./references/derivation-playbook.md).
   - Build the reusable component inside `src/components/ui/` first.
   - Register a live specimen of it in `/styleguide`.
   - Only then import and use it in the target page.

---

### Phase 4 — Deterministic Token Audit & Visual Verification

Read [visual-audit-rubric.md](./references/visual-audit-rubric.md) before delivering any UI work.

1. **Run the Token & Contrast Auditor:**
   ```bash
   python "<skill-dir>/scripts/audit_tokens.py" --project-dir "<project-root>" --strict
   ```
   Fix every reported raw color leak, unthemed utility class, banned pattern violation, and contrast failure.
2. **Browser Visual Audit ("Crop-and-Paste Test"):**
   - Render both desktop (`1440px`) and mobile (`375px`) viewports in a real browser when available and inspect screenshots side-by-side against the reference images.
   - Apply the **Crop-and-Paste Test** from [visual-audit-rubric.md](./references/visual-audit-rubric.md): if a newly built component or section were cropped and pasted directly onto the original Pinterest reference, would it belong seamlessly or stand out as a generic template?
   - Fix any visual drift, broken mobile reflow, missing focus state, or contrast issue before reporting completion.

---

## Reference & Resource Map (Load on Demand)

- [scripts/inspect_refs.py](./scripts/inspect_refs.py) — Phase 0 intake: reference image dimensions, stack detection, overwrite check, `ui-ux-pro-max` discovery.
- [scripts/audit_tokens.py](./scripts/audit_tokens.py) — Phase 4 linter: token drift, banned classes, WCAG contrast ratios.
- [references/design-md-template.md](./references/design-md-template.md) — Phase 1 `DESIGN.md` 8-section specification.
- [references/uix-pro-max-bridge.md](./references/uix-pro-max-bridge.md) — Phase 1 selective query rules & conflict resolution with `ui-ux-pro-max`.
- [references/derivation-playbook.md](./references/derivation-playbook.md) — Phases 2–3 rules for deriving unseen components across visual archetypes.
- [references/visual-audit-rubric.md](./references/visual-audit-rubric.md) — Phase 4 Crop-and-Paste Test, cohesion rubric, and responsive/a11y checks.
- [resources/tokens-template.css](./resources/tokens-template.css) — Phase 1 canonical CSS custom properties schema (+ optional Tailwind `@theme`).
- [resources/styleguide-blueprint.md](./resources/styleguide-blueprint.md) — Phase 2 specification for the 6-block interactive `/styleguide`.
- [examples/retro-arcade-design.example.md](./examples/retro-arcade-design.example.md) — Phase 1 gold-standard filled `DESIGN.md` example for specificity calibration.
