# `ui-ux-pro-max` Integration Bridge

`pinterest-to-ui` pairs visual art direction from user reference images with deterministic UX and engineering guidance from [`ui-ux-pro-max`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) when installed. This document prevents rule collisions between the two skills.

---

## 1. Conflict Resolution Matrix

| Decision Area | Winning Authority | Resolution Rule |
| :--- | :--- | :--- |
| **Color palette, surface tint, mood** | **Visual Reference** | Extract hex tokens directly from the reference images. Never run or adopt `ui-ux-pro-max` `--domain color` or `--design-system` palettes in Visual Reference Mode. |
| **Font character & pairing vibe** | **Visual Reference** (+ `--domain google-fonts` lookup) | Match the visual classification in the reference first; optionally query `--domain google-fonts` only to find a real licensed Google Font with matching geometry. |
| **Borders, radii, shadows, textures** | **Visual Reference** | Keep exact reference geometry (e.g., `0px` brutalist corners, `6px 6px 0` hard shadows, SVG torn edges). Ignore generic smooth-card defaults. |
| **Text & control contrast (WCAG AA)** | **WCAG Guardrail** (Harmonized) | Body text must meet `4.5:1` (`3:1` for large `>= 18pt` bold / `24px` display and interactive borders). If a reference color pair fails, keep the exact hue/chroma feel and adjust lightness minimally until `scripts/audit_tokens.py` passes. |
| **Touch targets, focus trap, forms, nav** | **`ui-ux-pro-max` (`--domain ux`)** | Apply `44x44px` tap targets, visible `:focus-visible`, modal focus restoration, inline field errors, and semantic HTML landmarks unconditionally. |
| **Section flow, IA & conversion order** | **`ui-ux-pro-max` (`--domain landing` / `product`)** | Use when the user hasn't dictated exact page sections; render every section using the Visual Reference's `Component Grammar`. |
| **Framework performance & patterns** | **`ui-ux-pro-max` (`--stack <stack>`)** | Apply stack-specific component, SSR/streaming, image sizing, and CSS rules without altering visual tokens. |

---

## 2. Mode A: Visual Reference Mode (Default — Reference Images Provided)

Use the `search_script` path discovered by `scripts/inspect_refs.py`. **Do NOT pass `--design-system`** in this mode. Run targeted queries (2–5 keywords per query, one dominant intent each):

```bash
# 1. Core UX & accessibility rules relevant to the page/components
python "<search_script>" "keyboard focus modal form validation" --domain ux

# 2. Page structure / landing hierarchy (when building marketing or portfolio pages)
python "<search_script>" "<product_type> hero hierarchy cta" --domain landing

# 3. Optional: find a real loadable Google Font matching the reference's visual style
python "<search_script>" "<pixel | editorial serif | geometric sans | monospace>" --domain google-fonts

# 4. Optional: accessible icon handling or motion presets if relevant
python "<search_script>" "decorative icon aria hidden button label" --domain icons
python "<search_script>" "scroll reveal stagger reduced motion" --domain gsap

# 5. Optional: charts/data-viz rules (only when building dashboards or stats)
python "<search_script>" "<metric type> accessible legend tooltip" --domain chart

# 6. Stack-specific implementation guidelines (use stack detected by inspect_refs.py)
python "<search_script>" "semantic tokens responsive layout accessibility" --stack <detected_stack>
```

### Supported `--stack` Values in `ui-ux-pro-max`
`react`, `nextjs`, `vue`, `svelte`, `astro`, `nuxtjs`, `nuxt-ui`, `angular`, `laravel`, `swiftui`, `react-native`, `flutter`, `jetpack-compose`, `html-tailwind`, `shadcn`, `threejs`, `javafx`, `wpf`, `winui`, `avalonia`, `uno`, `uwp`.

*(Note: When `shadcn` is detected, still override all default `shadcn` radius, border, shadow, and neutral gray variables with `design-tokens.css` so components reflect the Pinterest reference rather than stock `shadcn`.)*

---

## 3. Mode B: Fallback Mode (No Reference Images & No `DESIGN.md`)

Only when the user provides **zero** reference images and asks to invent a theme from text keywords alone:

1. If `ui-ux-pro-max` is installed, generate a baseline direction with:
   ```bash
   python "<search_script>" "<product_type> <industry> <theme_keywords>" --design-system -f markdown -p "<Project Name>"
   ```
2. Translate that direction into `DESIGN.md` (adding explicit `Component Grammar` and `Banned Patterns` sections) and `design-tokens.css`, then still stop at **Gate 1** for user approval before coding.
3. If `ui-ux-pro-max` is **not** installed, interview the user briefly on mood, palette, and typography before drafting `DESIGN.md`.

---

## 4. Standalone Graceful Degradation

If `scripts/inspect_refs.py` reports `ui-ux-pro-max` is **not installed**:
- Do not fail or ask to download anything mid-task.
- Rely on the built-in UX/accessibility rules in `DESIGN.md` Section 7, [derivation-playbook.md](./derivation-playbook.md), and [visual-audit-rubric.md](./visual-audit-rubric.md).
- Keep full fidelity on Phase 1 (`DESIGN.md` + `design-tokens.css`), Phase 2 (`/styleguide`), Phase 3 (`Component Grammar`), and Phase 4 (`audit_tokens.py` + browser audit).
