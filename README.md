# `pinterest-to-ui`

[![Python 3.9+ Stdlib](https://img.shields.io/badge/python-3.9%2B%20stdlib-blue)](#requirements)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](./LICENSE)

An AI coding agent skill that turns visual inspiration images (Pinterest pins, moodboards, UI screenshots) into a cohesive, non-generic design system (`DESIGN.md` + `design-tokens.css`), a reusable component kit, an interactive `/styleguide`, and visually audited production pages.

---

## Why This Exists

When an AI coding agent receives a Pinterest screenshot with a one-line prompt (*"build a retro website like this"*), two failure modes happen consistently:

1. **Immediate drift in initial build:** The agent jumps straight into page code without formalizing the visual rules, flattening textures, typography ratios, and geometry into generic framework defaults.
2. **Inconsistent future components:** Later, when you ask for a component not pictured in the screenshot (a login modal, pricing table, tabs, or toast), the agent falls back to stock gray/indigo cards and blurred shadows that clash with the theme.

`pinterest-to-ui` prevents both by enforcing a **2-Gate Design-System-First Workflow**, a strict **Component Grammar** contract, and deterministic **Python token & contrast auditing**.

---

## How the Workflow Works

```mermaid
flowchart LR
    A["Phase 0: Intake & Refs"] --> B["Phase 1: DESIGN.md + tokens.css"]
    B --> G1{"Gate 1: User Approval"}
    G1 --> C["Phase 2: Component Kit + /styleguide"]
    C --> G2{"Gate 2: Visual Review"}
    G2 --> D["Phase 3: Page Assembly & New Components"]
    D --> E["Phase 4: Token Audit + Crop-and-Paste Test"]
```

- **Visual References own Aesthetics:** Palette, surface textures, font character, border/radius/shadow geometry, signature assets, and banned patterns.
- **`ui-ux-pro-max` (optional companion) owns UX & Stack Engineering:** Automatically discovered when installed and queried strictly for UX ergonomics, accessibility, landing structure, charts, and stack patterns (`--domain ux`, `--domain landing`, `--stack ...`)—never overwriting your reference aesthetic.
- **Zero-Dependency Tooling:** Ships with pure Python 3 standard library scripts ([`scripts/inspect_refs.py`](./scripts/inspect_refs.py) and [`scripts/audit_tokens.py`](./scripts/audit_tokens.py)).

---

## Directory Structure

```text
pinterest-to-ui/
├── SKILL.md                              # Core 5-phase agent workflow & authority rules
├── README.md                             # Installation & step-by-step usage guide
├── LICENSE                               # MIT License
├── .gitignore
├── scripts/
│   ├── inspect_refs.py                   # Phase 0: image dimensions, stack detection, pro-max discovery
│   └── audit_tokens.py                   # Phase 4: token drift, banned classes, WCAG contrast check
├── references/
│   ├── design-md-template.md             # 8-section DESIGN.md specification template
│   ├── derivation-playbook.md            # Rules for deriving unseen components from theme grammar
│   ├── uix-pro-max-bridge.md             # Authority split & selective query guide for ui-ux-pro-max
│   └── visual-audit-rubric.md            # Browser Crop-and-Paste Test & delivery checklist
├── resources/
│   ├── tokens-template.css               # Canonical CSS custom properties (+ optional Tailwind v4 @theme)
│   └── styleguide-blueprint.md           # 6-block specification for the live /styleguide page
└── examples/
    └── retro-arcade-design.example.md    # Gold-standard filled DESIGN.md for specificity calibration
```

---

## Installation

Choose the setup that fits your agent environment (Antigravity, Claude Code, Cursor, Codex, or any Agent Skills compatible runner):

### Option 1 — Project-Local (Recommended for Teams)
Clone directly into your repository's skills directory:
```bash
git clone https://github.com/crispyrinux/pinterest-to-ui.git .agents/skills/pinterest-to-ui
```
*(Or `.claude/skills/pinterest-to-ui` depending on your agent tool.)*

### Option 2 — Global User Skills
Clone into your global skills directory so every project can use it:
```bash
# Example for ~/.agents/skills/ (adjust to ~/.gemini/config/skills/ or ~/.claude/skills/ as needed)
git clone https://github.com/crispyrinux/pinterest-to-ui.git ~/.agents/skills/pinterest-to-ui
```

### Option 3 — External Folder via `skills.json`
Keep `pinterest-to-ui/` inside any shared skills folder and register the parent folder in `skills.json`:
```json
{
  "entries": [
    {
      "path": "/path/to/your/skills-folder"
    }
  ]
}
```

> **Important:** Open a **new agent session** after installing or registering skills so the skill registry reloads.

### Optional Companion Skill (`ui-ux-pro-max`)
`pinterest-to-ui` works completely standalone. If [`nextlevelbuilder/ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) is also installed in any standard project or user skill directory (or pointed to via `UI_UX_PRO_MAX_DIR`), `scripts/inspect_refs.py` discovers it automatically.

---

## Step-by-Step Usage Guide

### Workflow A: Building a New Website from Pinterest References

#### Step 1 — Curate 2–4 Cohesive Reference Images
Create a `refs/` folder at the root of your web project (or attach images directly in chat):
```text
my-website/
├── refs/
│   ├── 01-hero-mood.png        # overall atmosphere, colors, framing
│   ├── 02-cards-layout.jpg     # card chrome, borders, spacing
│   └── 03-typography.png       # heading & body character (optional)
└── package.json
```
- **Keep one cohesive visual family per website.** Avoid mixing incompatible styles (e.g., 8-bit pixel arcade + editorial torn-paper collage) unless you explicitly specify which trait comes from which image.
- Supported formats: `.png`, `.jpg`, `.jpeg`, `.webp`, `.gif`.

#### Step 2 — Start the Session & Trigger `pinterest-to-ui`
In a **new chat session**, prompt the agent:
> *"Use the `pinterest-to-ui` skill. Analyze the reference images in `refs/` and design a `<website type, e.g. portfolio / SaaS landing / store>`. Follow the workflow starting with Phase 0 and Phase 1."*

The agent will automatically:
1. Run `scripts/inspect_refs.py` to inspect image dimensions, detect your framework stack (`nextjs`, `react`, `html-tailwind`, `astro`, `vue`, `svelte`, etc.), and locate `ui-ux-pro-max`.
2. Deconstruct the references and generate `DESIGN.md` + `design-tokens.css`.
3. **Stop at Gate 1** and present the design contract summary.

#### Step 3 — Review Gate 1 (`DESIGN.md` & `design-tokens.css`)
Check four areas before approving Gate 1:
- **Color Palette & Contrast:** Do the hex tokens match your Pinterest vibe while keeping text readable?
- **Typography:** Are the mapped Google Fonts / local fonts faithful to the reference character?
- **Signature Assets Strategy:** Does it clearly separate code-native CSS/SVG textures (grids, torn edges, hard shadows) from media/illustrations?
- **Component Grammar & Banned Patterns:** Do the container, border, shadow, and button laws explicitly forbid generic defaults (e.g., *"no blur shadows"*, *"no rounded-full pills"*)?

Request adjustments or reply **"Approved, proceed to Phase 2"**.

#### Step 4 — Review Gate 2 (Component Kit + Live `/styleguide`)
The agent builds reusable UI primitives inside `src/components/ui/` and an interactive `/styleguide` route (`styleguide.html` for static HTML) covering all 6 blocks defined in [`resources/styleguide-blueprint.md`](./resources/styleguide-blueprint.md): theme canvas, color swatches, type specimen, surface mechanics, interactive component states, and a mini-section composition.

Inspect `/styleguide` in your browser—verify hover, active/pressed, keyboard focus (`Tab`), and error states—then reply **"Styleguide looks good, proceed to Phase 3 & 4"**.

#### Step 5 — Page Assembly & Automated Verification
The agent composes your website pages exclusively from `src/components/ui/` and `design-tokens.css`, then runs:
1. `scripts/audit_tokens.py --strict` (verifying WCAG AA contrast, zero raw hex leaks, and zero banned framework classes).
2. A browser visual check at desktop (`1440px`) and mobile (`375px`) using the **Crop-and-Paste Test** ([`references/visual-audit-rubric.md`](./references/visual-audit-rubric.md)).

---

### Workflow B: Adding New Components Later (Without Breaking the Theme)

Once your project has `DESIGN.md` and `design-tokens.css`, you do **not** rerun Phases 1–2. Prompt:
> *"Using `pinterest-to-ui`, add a pricing modal and a newsletter signup form that strictly match our `DESIGN.md`."*

The agent jumps directly to **Phase 3**:
1. Reads `DESIGN.md` (`Component Grammar` + `Banned Patterns`) and [`references/derivation-playbook.md`](./references/derivation-playbook.md).
2. Builds the new reusable components inside `src/components/ui/` first.
3. Registers live specimens in `/styleguide`.
4. Integrates them into the target page and runs `scripts/audit_tokens.py --strict`.

---

## Prompt Cheat Sheet

| Goal | Example Prompt |
| :--- | :--- |
| **Start from `refs/` folder** | *"Use `pinterest-to-ui` on the images in `refs/` to build a retro game shop landing page. Stop at Gate 1 for my review."* |
| **Start with chat-uploaded images** | *"Use `pinterest-to-ui`. Use image 1 for color/surface and image 2 for typography/cards. Build `DESIGN.md` and `design-tokens.css` first."* |
| **Combine mixed references safely** | *"Use `pinterest-to-ui`. Take the dark pixel grid aesthetic from `ref-dark.jpg` and the editorial card spacing from `ref-layout.png`."* |
| **Add a missing component later** | *"Use `pinterest-to-ui` to build a multi-step checkout modal + toast notifications following `DESIGN.md`, register them in `/styleguide`, and run the token audit."* |
| **Audit an existing themed UI** | *"Run `pinterest-to-ui` Phase 4 token & visual audit against `DESIGN.md` and fix any drift."* |

---

## Running Helper Scripts Manually

Both scripts use **Python 3.9+ standard library only**:

```bash
# Phase 0: Inspect refs/, detect stack, and locate ui-ux-pro-max
python path/to/pinterest-to-ui/scripts/inspect_refs.py --project-dir .

# Phase 0 (custom refs path + JSON output)
python path/to/pinterest-to-ui/scripts/inspect_refs.py --project-dir . --refs moodboard/ --json

# Phase 4: Audit WCAG contrast, raw hex leaks, unthemed Tailwind utilities, and DESIGN.md bans
python path/to/pinterest-to-ui/scripts/audit_tokens.py --project-dir . --strict
```

If an intentional hex string must appear in code (such as a swatch label in `/styleguide`), append `/* audit-ignore */` or `{/* audit-ignore */}` on that line.

---

## Troubleshooting

- **The agent did not activate `pinterest-to-ui` automatically:** Ensure you started a **new session** after installation and mention `pinterest-to-ui` or `DESIGN.md` in your prompt.
- **`ui-ux-pro-max` was not detected:** Verify it sits in a standard `skills/ui-ux-pro-max/` directory containing `scripts/search.py`, or set `UI_UX_PRO_MAX_DIR=/path/to/ui-ux-pro-max`. Without it, `pinterest-to-ui` runs cleanly in standalone mode.
- **Need to flag custom banned classes in `audit_tokens.py`:** Pass additional regex rules via `--ban "<pattern>"`.

---

## Requirements & License

- **Requirements:** Python `3.9+` (standard library only; no `pip install` needed).
- **License:** [MIT](./LICENSE)
