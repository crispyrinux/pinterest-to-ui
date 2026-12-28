---
name: pinterest-to-ui
description: >-
  Translates visual reference images (Pinterest boards, moodboards, UI screenshots)
  into a cohesive, non-generic website UI, reusable component kit, and signature
  visual motifs (textures, compositional grids, procedural SVG diagrams, and
  style-matched focal assets). Use whenever the user supplies visual theme
  references, asks to build a themed website from inspiration images, wants a
  DESIGN.md + live /styleguide workflow, or asks to add new UI components that
  strictly match an existing custom theme.
---

# Pinterest / Visual Reference to UI System (`pinterest-to-ui`)

Build distinctive, art-directed interfaces from visual references—capturing **both** UI grammar (tokens, typography, component anatomy) **and** signature visual elements (surface textures, compositional ornaments, procedural graphics, and style-matched focal objects)—without losing UX rigor or drifting back to generic framework defaults.

## Authority Split (Strict Hierarchy)

1. **Visual Reference Images own AESTHETICS & VISUAL MOTIFS** — color palette, surface textures, typography character, border/radius/shadow geometry, compositional framing, signature visual motifs/objects, micro-interaction mood, and banned style patterns.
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

### Phase 1 — Visual DNA, Motif Inventory & Design Contract

Read [design-md-template.md](./references/design-md-template.md), [motif-engineering.md](./references/motif-engineering.md), [uix-pro-max-bridge.md](./references/uix-pro-max-bridge.md), and [tokens-template.css](./resources/tokens-template.css). Skim [retro-arcade-design.example.md](./examples/retro-arcade-design.example.md) once to calibrate specificity (never copy its theme; match its precision).

1. **Deconstruct the Reference Images into 6 Concrete Blocks:**
   - **Color Story & Surfaces:** Exact hex values for canvas, card/elevated surfaces, primary/muted ink, borders, and accents, plus state derivation rules (hover, active, focus, disabled).
   - **Typography Pairing & Compositional Type:** Display/heading, body, and mono/label fonts mapped to real loadable web fonts (Google Fonts or local fonts), plus any special typographic mechanics visible in the reference (e.g., rotated vertical rails, oversized index numerals, condensed uppercase headers).
   - **Signature Visual Motif Inventory (3–6 Concrete Elements — Mandatory):** Never stop at colors and fonts. Extract the actual non-UI visual elements visible in the user's images across the 4 universal categories in [motif-engineering.md](./references/motif-engineering.md):
     1. *Canvas & Spatial Field* (grids, grain, dot matrices, starfields, scanlines, halftone).
     2. *Structural & Editorial Chrome* (overshooting hairlines, ruler ticks, registration crosshairs, margin rails, stamps, figure tags, torn edges, HUD bars).
     3. *Procedural / Geometric Vector Graphics* (diagrams, mathematical curves/spirals, emblems, pixel ornaments, technical callouts) — implemented cleanly in SVG/CSS/Canvas using theme tokens.
     4. *Focal Objects & Illustrative / Sculptural Media* (3D objects, engraved/halftone subjects, photography, voxel/painted art) — **never** faked with crude hand-drawn SVG paths; specify the exact realization path (Image Gen with locked art-direction prompt + `mix-blend-mode`, CSS/SVG duotone/halftone treatment filter, or lightweight WebGL/Canvas) and ask at Gate 1 whether subjects should be **Literal** or **Domain-Translated** to the user's website topic.
   - **Observed Component Inventory:** Every concrete UI pattern visible in the reference images.
   - **Component Grammar (Derivation Rules) & Banned Patterns:** Define the construction laws for **any future component not shown in the references** (container anatomy, border/radius law, shadow/elevation law, interactive state mechanics, form controls, feedback badges, motion), followed by explicit **Banned Patterns**.
2. **Run Selective `ui-ux-pro-max` Queries (if detected by `inspect_refs.py`):**
   - Query `--domain ux` (and `--domain landing`, `--domain chart`, `--domain google-fonts`, `--domain icons`, or `--domain gsap` only when relevant) plus `--stack <detected-stack>` following [uix-pro-max-bridge.md](./references/uix-pro-max-bridge.md).
   - Merge only UX, accessibility, layout structure, and stack rules into `DESIGN.md`. Discard any aesthetic suggestion that contradicts the visual reference.
3. **Write Deliverables:**
   - Create `DESIGN.md` at the project root using [design-md-template.md](./references/design-md-template.md).
   - Create `design-tokens.css` (in the project's stylesheet folder or root) using the variable naming schema in [tokens-template.css](./resources/tokens-template.css).
4. **GATE 1 (Mandatory User Approval):**
   - Present a concise summary of `DESIGN.md`: theme direction, palette, font pairing, **planned Visual Motifs (`src/components/motifs/`) & focal asset strategy** (explicitly asking *Literal vs. Domain-Translated* if focal objects exist, and requesting approval before generating external image assets), and key `Component Grammar` rules.
   - **Wait for user approval** before building components or generating assets.

---

### Phase 2 — Component Kit, Signature Motifs & Live `/styleguide`

Do **not** build full product pages yet. Read [styleguide-blueprint.md](./resources/styleguide-blueprint.md), [derivation-playbook.md](./references/derivation-playbook.md), and [motif-engineering.md](./references/motif-engineering.md).

1. **Build Reusable UI Primitives (`src/components/ui/` or stack equivalent):**
   - Implement the **Observed Reference Components** identified in Phase 1.
   - Implement the **Derived Core Primitives** (`Button`, `Card`/`Surface`, `Input`/`Select`/`Field`, `Badge`/`Progress`, `Modal`/`Dialog`, `Header`/`Nav`) strictly from the `Component Grammar` and semantic tokens in `design-tokens.css`.
2. **Build Signature Visual Motifs (`src/components/motifs/` or stack equivalent):**
   - Implement the concrete visual elements specified in `DESIGN.md` Section 4 (canvas textures/grids, structural ornaments, procedural geometric SVG components, and focal-object wrappers/filters or approved generated assets).
   - Obey the **Anti-Naive-SVG Law** in [motif-engineering.md](./references/motif-engineering.md): never hand-draw realistic/sculptural objects with sloppy SVG paths.
3. **Build the Interactive `/styleguide` Page (`styleguide.html` for static projects):**
   - Render all **7 blocks** specified in [styleguide-blueprint.md](./resources/styleguide-blueprint.md), including the dedicated **Signature Motifs & Visual Elements Gallery** and a mini-composition section proving UI + motifs work together.
4. **GATE 2 (Mandatory Visual Review):**
   - Tell the user how to view `/styleguide` (or preview it in the browser if available) so they can verify both UI controls and signature visual motifs.
   - **Wait for user sign-off** before assembling full pages.

---

### Phase 3 — Page Assembly & New Component Protocol

1. **Compose Pages from BOTH `src/components/ui/` AND `src/components/motifs/`:**
   - Every page section must consume `src/components/ui/` primitives, `var(--...)` tokens from `design-tokens.css`, **and** integrate the planned `src/components/motifs/` elements (backdrop field, structural framing, geometric graphics, focal objects) so pages carry the reference's real visual richness rather than a flat color-only shell.
   - Never introduce raw hex values, default framework gray/blue palettes (`bg-slate-*`, `text-gray-*`, `bg-blue-*`), or unapproved border-radius/shadow utilities inside page files.
2. **Mandatory Protocol When a New Component Is Needed** (e.g., Pricing Table, Tabs, Accordion, Toast, Drawer, Data Table, Checkout Form):
   - Re-read `Component Grammar` & `Banned Patterns` in `DESIGN.md` plus the matching recipe in [derivation-playbook.md](./references/derivation-playbook.md).
   - Build the reusable component inside `src/components/ui/` first.
   - Register a live specimen of it in `/styleguide`.
   - Only then import and use it in the target page.

---

### Phase 4 — Deterministic Token & Motif Audit + Visual Verification

Read [visual-audit-rubric.md](./references/visual-audit-rubric.md) before delivering any UI work.

1. **Run the Token, Contrast & Motif Usage Auditor:**
   ```bash
   python "<skill-dir>/scripts/audit_tokens.py" --project-dir "<project-root>" --strict
   ```
   Fix every reported raw color leak, unthemed utility class, banned pattern violation, contrast failure, and unused/missing motif warning.
2. **Browser Visual Audit ("Crop-and-Paste Test" & "Anti-Color-Only-Shell Check"):**
   - Render both desktop (`1440px`) and mobile (`375px`) viewports in a real browser when available and inspect screenshots side-by-side against the reference images.
   - Apply both tests from [visual-audit-rubric.md](./references/visual-audit-rubric.md):
     1. **Crop-and-Paste Test:** Would a newly derived component belong seamlessly if cropped and pasted onto the original reference?
     2. **Anti-Color-Only-Shell Check:** Are the reference's signature non-UI visual elements (textures, compositional framing, procedural graphics, focal object treatments) visibly present and well-crafted—or is the page merely a plain layout wearing the reference's colors?
   - Fix any visual drift, flat/barren sections, broken mobile reflow, missing focus state, or contrast issue before reporting completion.

---

## Reference & Resource Map (Load on Demand)

- [scripts/inspect_refs.py](./scripts/inspect_refs.py) — Phase 0 intake: reference image dimensions, stack detection, overwrite check, `ui-ux-pro-max` discovery.
- [scripts/audit_tokens.py](./scripts/audit_tokens.py) — Phase 4 linter: token drift, banned classes, WCAG contrast ratios, and motif adoption checks.
- [references/design-md-template.md](./references/design-md-template.md) — Phase 1 `DESIGN.md` 8-section specification (including Signature Visual Motif Inventory).
- [references/motif-engineering.md](./references/motif-engineering.md) — Phases 1–3 theme-agnostic guide for realizing textures, ornaments, procedural SVG graphics, and focal objects (with Anti-Naive-SVG rules).
- [references/uix-pro-max-bridge.md](./references/uix-pro-max-bridge.md) — Phase 1 selective query rules & conflict resolution with `ui-ux-pro-max`.
- [references/derivation-playbook.md](./references/derivation-playbook.md) — Phases 2–3 rules for deriving unseen UI components across visual archetypes.
- [references/visual-audit-rubric.md](./references/visual-audit-rubric.md) — Phase 4 Crop-and-Paste Test, Anti-Color-Only-Shell check, and responsive/a11y rubric.
- [resources/tokens-template.css](./resources/tokens-template.css) — Phase 1 canonical CSS custom properties schema (+ optional Tailwind `@theme`).
- [resources/styleguide-blueprint.md](./resources/styleguide-blueprint.md) — Phase 2 specification for the 7-block interactive `/styleguide` (UI kit + Motifs gallery).
- [examples/retro-arcade-design.example.md](./examples/retro-arcade-design.example.md) — Phase 1 gold-standard filled `DESIGN.md` example for specificity calibration.
