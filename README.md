# `pinterest-to-ui`

[![Version: 2.0](https://img.shields.io/badge/version-2.0-purple)](#whats-new-in-v20)
[![Python 3.9+ Stdlib](https://img.shields.io/badge/python-3.9%2B%20stdlib-blue)](#requirements--license)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](./LICENSE)

An AI coding agent skill that turns visual inspiration images (Pinterest pins, moodboards, UI screenshots) into a cohesive, art-directed design system (`DESIGN.md` + `design-tokens.css`), reusable UI primitives (`src/components/ui/`), **signature visual motifs (`src/components/motifs/`)**, an interactive 7-block `/styleguide`, and visually + deterministically audited pages.

---

## Why This Exists

When an AI coding agent receives Pinterest screenshots with a one-line prompt (*"build a website like this"*), three failure modes happen consistently:

1. **Color-Only Shell:** The agent copies only the hex colors and a rough font pairing, ignoring the actual visual elements that give the reference its character—surface textures, fine grids, framing ornaments, geometric diagrams, or styled focal objects.
2. **Crude Hand-Drawn SVGs:** When asked to recreate sculptural, 3D, engraved, or illustrative objects from a moodboard, agents often guess sloppy `<svg><path>` curves that ruin the page.
3. **Inconsistent Future Components:** When you later ask for a component not pictured in the screenshot (a login modal, pricing table, tabs, or toast), the agent falls back to stock gray/indigo cards and blurred shadows that clash with your theme.

`pinterest-to-ui` solves all three with a **2-Gate Design-System-First Workflow**, a **Theme-Agnostic Visual Motif Engine**, a strict **Component Grammar** contract, and pure-Python **token, contrast, and motif-adoption auditing**.

---

## What's New in v2.0

- **Theme-Agnostic Visual Motif Engine ([`references/motif-engineering.md`](./references/motif-engineering.md)):** Extracts *whatever* non-UI visual elements exist in your uploaded references across 4 universal categories—*Canvas & Spatial Field*, *Structural & Editorial Chrome*, *Procedural / Geometric Vectors*, and *Focal Objects / Treated Media*—and routes each to the right technical implementation.
- **Anti-Naive-SVG Law + 3-Path Focal Object Pipeline:** Prohibits crude hand-coded SVG blobs for realistic/sculptural objects; uses Locked-Medium Image Generation (+ `mix-blend-mode`), CSS/SVG Duotone/Halftone Treatment Filters, or lightweight interactive 3D/Canvas instead.
- **Literal vs. Domain-Translated Check (Gate 1):** Automatically asks whether recognizable focal objects from your references should stay literal or adapt to your website's subject matter in the exact same visual medium.
- **Dedicated `src/components/motifs/` + 7-Block `/styleguide`:** Review both UI primitives *and* live signature motifs before full page assembly.
- **Anti-"Color-Only Shell" Audit:** [`scripts/audit_tokens.py`](./scripts/audit_tokens.py) now verifies that planned motif components declared in `DESIGN.md` actually exist and are rendered in your app pages.

---

## How the Workflow Works

```mermaid
flowchart LR
    A["Phase 0: Intake & Refs"] --> B["Phase 1: DESIGN.md + Motif Inventory + tokens.css"]
    B --> G1{"Gate 1: User Approval"}
    G1 --> C["Phase 2: ui/ + motifs/ + 7-Block /styleguide"]
    C --> G2{"Gate 2: Visual Review"}
    G2 --> D["Phase 3: Page Assembly & New Components"]
    D --> E["Phase 4: Token & Motif Audit + Visual Rubric"]
```

- **Visual References own Aesthetics & Visual Motifs:** Palette, surface textures, typography character, border/radius/shadow geometry, compositional ornaments, procedural graphics, focal object treatments, and banned patterns.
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
│   └── audit_tokens.py                   # Phase 4: token drift, banned classes, WCAG contrast & motif usage audit
├── references/
│   ├── design-md-template.md             # 8-section DESIGN.md specification template (with Motif Inventory)
│   ├── motif-engineering.md              # Theme-agnostic guide for textures, ornaments, SVG graphics & focal objects
│   ├── derivation-playbook.md            # Rules for deriving unseen UI components from theme grammar
│   ├── uix-pro-max-bridge.md             # Authority split & selective query guide for ui-ux-pro-max
│   └── visual-audit-rubric.md            # Crop-and-Paste Test, Anti-Color-Only-Shell & delivery checklist
├── resources/
│   ├── tokens-template.css               # Canonical CSS custom properties (+ optional Tailwind v4 @theme)
│   └── styleguide-blueprint.md           # 7-block specification for the live /styleguide page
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
│   ├── 02-elements-detail.jpg  # signature graphics, textures, focal objects
│   └── 03-typography.png       # heading & body character (optional)
└── package.json
```
- **Keep one cohesive visual family per website.** Avoid mixing incompatible styles unless you explicitly specify which trait comes from which image.
- Supported formats: `.png`, `.jpg`, `.jpeg`, `.webp`, `.gif`.

#### Step 2 — Start the Session & Trigger `pinterest-to-ui`
In a **new chat session**, prompt the agent:
> *"Use the `pinterest-to-ui` skill. Analyze the reference images in `refs/` and design a `<website type, e.g. portfolio / SaaS landing / store>`. Follow the workflow starting with Phase 0 and Phase 1."*

The agent will automatically:
1. Run `scripts/inspect_refs.py` to inspect image dimensions, detect your framework stack (`nextjs`, `react`, `html-tailwind`, `astro`, `vue`, `svelte`, etc.), and locate `ui-ux-pro-max`.
2. Deconstruct both the UI DNA **and** 3–6 signature visual motifs from your images, then generate `DESIGN.md` + `design-tokens.css`.
3. **Stop at Gate 1** and present the design contract summary (including whether focal objects should be *Literal* or *Domain-Translated*).

#### Step 3 — Review Gate 1 (`DESIGN.md` & `design-tokens.css`)
Check five areas before approving Gate 1:
- **Color Palette & Contrast:** Do the hex tokens match your Pinterest vibe while keeping text readable?
- **Typography & Compositional Type:** Are fonts and special typographic mechanics accurate to the reference?
- **Signature Visual Motif Inventory:** Did the agent capture the actual non-UI visual elements (textures, grids, structural chrome, geometric graphics, focal objects) from your images?
- **Focal Object Mode:** Confirm whether focal objects stay literal or adapt to your website's domain in the same visual medium (and approve asset generation if needed).
- **Component Grammar & Banned Patterns:** Do container, border, shadow, and button laws prohibit generic defaults?

Request adjustments or reply **"Approved, proceed to Phase 2"**.

#### Step 4 — Review Gate 2 (`src/components/ui/` + `src/components/motifs/` + Live `/styleguide`)
The agent builds both reusable UI primitives (`src/components/ui/`) **and** signature visual motifs (`src/components/motifs/`), then wires an interactive `/styleguide` route (`styleguide.html` for static HTML) covering all **7 blocks** defined in [`resources/styleguide-blueprint.md`](./resources/styleguide-blueprint.md).

Inspect `/styleguide` in your browser—verify the motifs gallery, UI states (`hover`, `active`, `Tab` focus, errors), and the combined mini-section—then reply **"Styleguide looks good, proceed to Phase 3 & 4"**.

#### Step 5 — Page Assembly & Automated Verification
The agent composes your pages from `src/components/ui/`, `src/components/motifs/`, and `design-tokens.css`, then runs:
1. `scripts/audit_tokens.py --strict` (verifying WCAG AA contrast, zero raw hex leaks, zero banned framework classes, and active usage of planned motif components).
2. A browser visual check at desktop (`1440px`) and mobile (`375px`) using the **Crop-and-Paste Test** and **Anti-Color-Only-Shell Check** ([`references/visual-audit-rubric.md`](./references/visual-audit-rubric.md)).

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
| **Start from `refs/` folder** | *"Use `pinterest-to-ui` on the images in `refs/` to build my developer portfolio. Extract both UI rules and signature visual elements, and stop at Gate 1 for my review."* |
| **Start with chat-uploaded images** | *"Use `pinterest-to-ui`. Capture the grid, framing ornaments, and object treatment from these images—translate the focal objects to my SaaS domain. Start with `DESIGN.md` and `design-tokens.css`."* |
| **Combine mixed references safely** | *"Use `pinterest-to-ui`. Take the technical grid & ornaments from image 1 and the monochrome focal object style from image 2."* |
| **Add a missing component later** | *"Use `pinterest-to-ui` to build a multi-step checkout modal + toast notifications following `DESIGN.md`, register them in `/styleguide`, and run the audit."* |
| **Audit an existing themed UI** | *"Run `pinterest-to-ui` Phase 4 token, motif, and visual audit against `DESIGN.md` and fix any drift or color-only sections."* |

---

## Running Helper Scripts Manually

Both scripts use **Python 3.9+ standard library only**:

```bash
# Phase 0: Inspect refs/, detect stack, and locate ui-ux-pro-max
python path/to/pinterest-to-ui/scripts/inspect_refs.py --project-dir .

# Phase 0 (custom refs path + JSON output)
python path/to/pinterest-to-ui/scripts/inspect_refs.py --project-dir . --refs moodboard/ --json

# Phase 4: Audit WCAG contrast, raw hex leaks, unthemed Tailwind utilities, DESIGN.md bans, and motif adoption
python path/to/pinterest-to-ui/scripts/audit_tokens.py --project-dir . --strict

# Phase 4 (skip motif adoption check if auditing a token-only library)
python path/to/pinterest-to-ui/scripts/audit_tokens.py --project-dir . --strict --skip-motif-check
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
