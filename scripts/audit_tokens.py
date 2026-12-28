#!/usr/bin/env python3
"""
Phase 4 token-drift, WCAG contrast & motif-adoption auditor for pinterest-to-ui
(pure Python 3 standard library).

Checks:
1. WCAG 2.x contrast ratios across semantic color pairs in design-tokens.css.
2. Raw hardcoded hex/rgb/hsl/oklch color literals leaked into UI source files.
3. Unthemed default Tailwind palette classes (slate/gray/indigo/blue/purple/etc.).
4. Banned visual utility patterns inferred from DESIGN.md or passed via --ban.
5. Anti-"Color-Only Shell" check: verifies planned motif components in DESIGN.md
   Section 4 are implemented and referenced in application source files.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
if sys.stderr.encoding and sys.stderr.encoding.lower() != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

SOURCE_EXTENSIONS = {".tsx", ".jsx", ".ts", ".js", ".vue", ".svelte", ".astro", ".html", ".css", ".scss"}
SKIP_DIRS = {"node_modules", ".git", ".next", ".nuxt", ".svelte-kit", ".astro", "dist", "build", "coverage", "out"}

DEFAULT_TOKEN_PATHS = (
    "design-tokens.css",
    "tokens.css",
    "src/styles/design-tokens.css",
    "src/design-tokens.css",
    "src/app/design-tokens.css",
    "app/design-tokens.css",
    "styles/design-tokens.css",
)

CSS_VAR_DECL_RE = re.compile(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;\}]+);")
CSS_VAR_REF_RE = re.compile(r"^var\(\s*(--[a-zA-Z0-9_-]+)\s*(?:,\s*([^)]+))?\)$")
HEX_COLOR_RE = re.compile(r"(?<![a-zA-Z0-9_-])#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b")
FUNC_COLOR_RE = re.compile(r"\b(?:rgba?|hsla?|oklch)\(\s*[^v][^)]*\)")

UNTHEMED_TW_RE = re.compile(
    r"\b(?:bg|text|border|ring|from|via|to|fill|stroke)-"
    r"(?:slate|gray|zinc|neutral|stone|red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|indigo|violet|purple|fuchsia|pink|rose)-"
    r"(?:50|[1-9]00|950)(?:/[0-9]{1,3})?\b"
)

MOTIF_TABLE_ROW_RE = re.compile(r"^\|\s*`<?([A-Z][A-Za-z0-9_-]{2,})>?`\s*\|")
TEMPLATE_PLACEHOLDER_MOTIFS = {"BackdropMotif", "ChromeMotif", "GraphicMotif", "FocalObjectMotif", "ComponentName"}

SEMANTIC_CONTRAST_CHECKS: Sequence[Tuple[str, str, float, str]] = (
    ("--ink-primary", "--surface-canvas", 4.5, "Primary text on canvas"),
    ("--ink-primary", "--surface-card", 4.5, "Primary text on card surface"),
    ("--ink-secondary", "--surface-canvas", 4.5, "Secondary text on canvas"),
    ("--ink-secondary", "--surface-card", 4.5, "Secondary text on card surface"),
    ("--accent-on-primary", "--accent-primary", 4.5, "Label on primary button/accent"),
    ("--border-default", "--surface-canvas", 3.0, "Default component border on canvas (non-text 3:1)"),
)

FALLBACK_CONTRAST_CHECKS: Sequence[Tuple[str, str, float, str]] = (
    ("--color-text", "--color-background", 4.5, "Text on background"),
    ("--color-on-primary", "--color-primary", 4.5, "Label on primary"),
)

BANNED_HINTS_MAP: Sequence[Tuple[re.Pattern[str], re.Pattern[str], str]] = (
    (
        re.compile(r"(?:no|ban|forbid|dilarang|tanpa)[^\n]{0,40}(?:blur\s*shadow|soft\s*shadow|shadow\s*blur)", re.I),
        re.compile(r"\bshadow-(?:sm|md|lg|xl|2xl)\b"),
        "Soft blurred Tailwind shadow class used despite hard-shadow/no-blur rule in DESIGN.md",
    ),
    (
        re.compile(r"(?:no|ban|forbid|dilarang|tanpa)[^\n]{0,40}(?:glassmorphism|backdrop[- ]blur)", re.I),
        re.compile(r"\bbackdrop-blur(?:-[a-z0-9]+)?\b"),
        "Backdrop-blur / glassmorphism utility used despite ban in DESIGN.md",
    ),
    (
        re.compile(r"(?:no|ban|forbid|dilarang|tanpa)[^\n]{0,40}(?:gradient)", re.I),
        re.compile(r"\b(?:bg-gradient-to-[a-z]+|bg-linear-to-[a-z]+|linear-gradient\()"),
        "Gradient utility/function used despite gradient ban in DESIGN.md",
    ),
    (
        re.compile(r"(?:no|ban|forbid|dilarang|tanpa)[^\n]{0,40}(?:pill|rounded-full)", re.I),
        re.compile(r"\brounded-full\b"),
        "Pill radius (rounded-full) used despite sharp/non-pill rule in DESIGN.md",
    ),
)


def strip_css_comments(text: str) -> str:
    return re.sub(r"/\*.*?\*/", "", text, flags=re.S)


def parse_css_tokens(token_file: Path) -> Dict[str, str]:
    raw = strip_css_comments(token_file.read_text(encoding="utf-8", errors="replace"))
    tokens: Dict[str, str] = {}
    for match in CSS_VAR_DECL_RE.finditer(raw):
        tokens[match.group(1).strip()] = match.group(2).strip()

    def resolve(name: str, depth: int = 0) -> str:
        val = tokens.get(name, "")
        if depth > 8 or not val:
            return val
        ref = CSS_VAR_REF_RE.match(val)
        if not ref:
            return val
        target, fallback = ref.group(1), ref.group(2)
        if target in tokens:
            return resolve(target, depth + 1)
        return fallback.strip() if fallback else val

    return {k: resolve(k) for k in tokens}


def hex_to_rgb(value: str) -> Optional[Tuple[int, int, int]]:
    v = value.strip()
    if not v.startswith("#"):
        return None
    h = v[1:]
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    elif len(h) == 8:
        h = h[:6]
    if len(h) != 6:
        return None
    try:
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    except ValueError:
        return None


def relative_luminance(rgb: Tuple[int, int, int]) -> float:
    channels = []
    for channel in rgb:
        s = channel / 255.0
        # WCAG 2.x piecewise sRGB linearization threshold is 0.04045.
        channels.append(s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast_ratio(c1: Tuple[int, int, int], c2: Tuple[int, int, int]) -> float:
    l1, l2 = relative_luminance(c1), relative_luminance(c2)
    bright, dark = (l1, l2) if l1 >= l2 else (l2, l1)
    return (bright + 0.05) / (dark + 0.05)


def evaluate_token_contrasts(tokens: Dict[str, str]) -> List[Dict[str, Any]]:
    pairs = SEMANTIC_CONTRAST_CHECKS if "--surface-canvas" in tokens else FALLBACK_CONTRAST_CHECKS
    results: List[Dict[str, Any]] = []
    for fg_name, bg_name, minimum, label in pairs:
        if fg_name not in tokens or bg_name not in tokens:
            continue
        fg_rgb = hex_to_rgb(tokens[fg_name])
        bg_rgb = hex_to_rgb(tokens[bg_name])
        if not fg_rgb or not bg_rgb:
            continue
        ratio = round(contrast_ratio(fg_rgb, bg_rgb), 2)
        results.append(
            {
                "label": label,
                "foreground": f"{fg_name} ({tokens[fg_name]})",
                "background": f"{bg_name} ({tokens[bg_name]})",
                "ratio": ratio,
                "required": minimum,
                "passed": ratio >= minimum,
            }
        )
    return results


def extract_banned_rules(design_md: Optional[Path], extra_bans: Sequence[str]) -> List[Tuple[re.Pattern[str], str]]:
    rules: List[Tuple[re.Pattern[str], str]] = []
    if design_md and design_md.is_file():
        text = design_md.read_text(encoding="utf-8", errors="replace")
        for trigger_re, code_re, reason in BANNED_HINTS_MAP:
            if trigger_re.search(text):
                rules.append((code_re, reason))
    for pattern in extra_bans:
        rules.append((re.compile(pattern), f"Matched custom banned pattern `{pattern}`"))
    return rules


def extract_declared_motifs(design_md: Optional[Path]) -> List[str]:
    """Read planned motif component names from DESIGN.md Section 4 table."""
    if not design_md or not design_md.is_file():
        return []
    text = design_md.read_text(encoding="utf-8", errors="replace")
    in_section_4 = False
    motifs: List[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if re.match(r"^##\s+4\.", stripped):
            in_section_4 = True
            continue
        if in_section_4 and re.match(r"^##\s+5\.", stripped):
            break
        if not in_section_4:
            continue
        m = MOTIF_TABLE_ROW_RE.match(stripped)
        if m:
            name = m.group(1)
            if name not in TEMPLATE_PLACEHOLDER_MOTIFS and name not in motifs:
                motifs.append(name)
    return motifs


def audit_motif_adoption(
    declared_motifs: Sequence[str],
    files: Sequence[Path],
    project_dir: Path,
) -> Dict[str, Any]:
    """Verify planned motifs from DESIGN.md are implemented and referenced in app code."""
    file_contents: Dict[Path, str] = {}
    motif_dir_files: List[Path] = []
    for fpath in files:
        try:
            file_contents[fpath] = fpath.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if "motifs" in [part.lower() for part in fpath.parts]:
            motif_dir_files.append(fpath)

    issues: List[Dict[str, str]] = []
    checked: List[Dict[str, Any]] = []

    for motif in declared_motifs:
        name_re = re.compile(rf"\b{re.escape(motif)}\b")
        matching_files = [p for p, content in file_contents.items() if name_re.search(content)]
        defined_in = [
            p for p in matching_files
            if p.stem.lower() == motif.lower() or "motifs" in [part.lower() for part in p.parts]
        ]
        used_outside_motif_dir = [
            p for p in matching_files
            if "motifs" not in [part.lower() for part in p.parts]
            and p.stem.lower() != motif.lower()
        ]
        # Allow single-file static HTML sites where the motif id/class/comment is rendered directly in HTML.
        used_in_html = [p for p in matching_files if p.suffix.lower() in {".html", ".astro"}]

        implemented = len(matching_files) > 0
        used = len(used_outside_motif_dir) > 0 or len(used_in_html) > 0

        checked.append(
            {
                "motif": motif,
                "implemented": implemented,
                "used": used,
                "files": [
                    p.relative_to(project_dir).as_posix() if p.is_relative_to(project_dir) else p.as_posix()
                    for p in matching_files[:5]
                ],
            }
        )

        if not implemented:
            issues.append(
                {
                    "motif": motif,
                    "kind": "missing-motif",
                    "message": f"Planned motif `{motif}` from DESIGN.md Section 4 was not found in source files (Color-Only Shell risk).",
                }
            )
        elif not used and defined_in:
            issues.append(
                {
                    "motif": motif,
                    "kind": "unused-motif",
                    "message": f"Motif `{motif}` is defined in motifs/ but never imported or rendered in any page/layout file.",
                }
            )

    return {
        "declared_count": len(declared_motifs),
        "motif_dir_files": len(motif_dir_files),
        "checked": checked,
        "issues": issues,
    }


def find_token_file(project_dir: Path, explicit_token_file: Optional[str]) -> Optional[Path]:
    if explicit_token_file:
        p = Path(explicit_token_file)
        target = p if p.is_absolute() else (project_dir / p)
        return target.resolve() if target.is_file() else None
    for rel in DEFAULT_TOKEN_PATHS:
        candidate = project_dir / rel
        if candidate.is_file():
            return candidate.resolve()
    return None


def iter_source_files(project_dir: Path, explicit_src: Optional[List[str]], skip_files: Set[Path]) -> List[Path]:
    roots: List[Path] = []
    if explicit_src:
        for item in explicit_src:
            p = Path(item)
            roots.append((p if p.is_absolute() else (project_dir / p)).resolve())
    else:
        for folder in ("src", "app", "components", "pages"):
            candidate = project_dir / folder
            if candidate.is_dir():
                roots.append(candidate.resolve())
        if not roots:
            roots.append(project_dir.resolve())

    collected: List[Path] = []
    seen: Set[Path] = set()
    for root in roots:
        if root.is_file():
            if root not in skip_files and root.suffix.lower() in SOURCE_EXTENSIONS:
                collected.append(root)
            continue
        if not root.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            base = Path(dirpath)
            for fname in sorted(filenames):
                fpath = (base / fname).resolve()
                if fpath in seen or fpath in skip_files:
                    continue
                if fpath.suffix.lower() in SOURCE_EXTENSIONS:
                    seen.add(fpath)
                    collected.append(fpath)
    return collected


def scan_file(
    file_path: Path,
    project_dir: Path,
    banned_rules: Sequence[Tuple[re.Pattern[str], str]],
) -> List[Dict[str, Any]]:
    findings: List[Dict[str, Any]] = []
    try:
        lines = file_path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return findings

    try:
        rel = file_path.relative_to(project_dir).as_posix()
    except ValueError:
        rel = file_path.as_posix()

    in_theme_block = False
    for idx, line in enumerate(lines, 1):
        if "audit-ignore" in line:
            continue
        stripped = line.strip()
        if stripped.startswith(("//", "/*", "*")):
            continue
        # Skip CSS custom property declarations inside :root / @theme blocks in global CSS files.
        if re.match(r"^(?::root|@theme\b|\[data-theme)", stripped):
            in_theme_block = True
        if in_theme_block:
            if "}" in stripped:
                in_theme_block = False
            if CSS_VAR_DECL_RE.search(stripped):
                continue

        for hex_match in HEX_COLOR_RE.finditer(line):
            findings.append(
                {
                    "file": rel,
                    "line": idx,
                    "kind": "raw-color",
                    "match": hex_match.group(0),
                    "message": "Hardcoded hex color outside design-tokens.css; replace with a semantic CSS variable.",
                }
            )

        for fn_match in FUNC_COLOR_RE.finditer(line):
            findings.append(
                {
                    "file": rel,
                    "line": idx,
                    "kind": "raw-color",
                    "match": fn_match.group(0),
                    "message": "Hardcoded color function outside design-tokens.css; replace with a semantic token.",
                }
            )

        for tw_match in UNTHEMED_TW_RE.finditer(line):
            findings.append(
                {
                    "file": rel,
                    "line": idx,
                    "kind": "unthemed-utility",
                    "match": tw_match.group(0),
                    "message": "Default Tailwind palette class bypasses theme tokens.",
                }
            )

        for ban_re, reason in banned_rules:
            for ban_match in ban_re.finditer(line):
                findings.append(
                    {
                        "file": rel,
                        "line": idx,
                        "kind": "banned-pattern",
                        "match": ban_match.group(0),
                        "message": reason,
                    }
                )

    return findings


def render_markdown(report: Dict[str, Any]) -> str:
    motifs = report["motifs"]
    lines = ["## `pinterest-to-ui` Token, Contrast & Motif Audit", ""]
    lines.append(f"- **Token file:** `{report['token_file'] or 'not found'}`")
    lines.append(f"- **Scanned source files:** `{report['scanned_files']}`")
    lines.append(f"- **Contrast failures:** `{report['contrast_failures']}`")
    lines.append(f"- **Code drift findings:** `{len(report['findings'])}`")
    lines.append(
        f"- **Declared motifs checked:** `{motifs['declared_count']}` "
        f"(issues: `{len(motifs['issues'])}`)"
    )

    if report["contrasts"]:
        lines.extend(["", "### Semantic Token Contrast (WCAG 2.x)"])
        for c in report["contrasts"]:
            verdict = "PASS" if c["passed"] else "FAIL"
            lines.append(
                f"- **{verdict}** `{c['ratio']}:1` (min `{c['required']}:1`) — {c['label']}: `{c['foreground']}` on `{c['background']}`"
            )

    if motifs["issues"]:
        lines.extend(["", "### Motif Adoption Issues (Anti-Color-Only-Shell)"])
        for item in motifs["issues"]:
            lines.append(f"- [{item['kind']}] `{item['motif']}` — {item['message']}")

    if report["findings"]:
        lines.extend(["", "### Code Drift & Banned Pattern Findings"])
        for item in report["findings"][:60]:
            lines.append(f"- `{item['file']}:{item['line']}` [{item['kind']}] `{item['match']}` — {item['message']}")
        extra = len(report["findings"]) - 60
        if extra > 0:
            lines.append(f"- ...and {extra} additional finding(s).")
    elif report["token_file"] and report["contrast_failures"] == 0 and not motifs["issues"]:
        lines.extend(["", "All semantic token contrasts pass, planned motifs are active, and zero token-drift leaks were found."])

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit token drift, banned patterns, WCAG token contrast, and motif adoption.")
    parser.add_argument("--project-dir", default=".", help="Project root directory (default: current directory)")
    parser.add_argument("--tokens", default=None, help="Explicit path to design-tokens.css")
    parser.add_argument("--src", nargs="*", default=None, help="Optional source directories or files to scan")
    parser.add_argument("--ban", action="append", default=[], help="Additional regex pattern(s) to flag in source code")
    parser.add_argument("--skip-motif-check", action="store_true", help="Skip DESIGN.md Section 4 motif adoption checks")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 if any contrast, drift, or motif issue occurs")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of Markdown")
    args = parser.parse_args()

    project_dir = Path(args.project_dir).expanduser().resolve()
    if not project_dir.is_dir():
        print(f"Error: project directory does not exist: {project_dir}", file=sys.stderr)
        return 2

    token_file = find_token_file(project_dir, args.tokens)
    tokens = parse_css_tokens(token_file) if token_file else {}
    contrasts = evaluate_token_contrasts(tokens) if tokens else []
    contrast_failures = sum(1 for c in contrasts if not c["passed"])

    design_md = project_dir / "DESIGN.md"
    banned_rules = extract_banned_rules(design_md if design_md.is_file() else None, args.ban)

    skip: Set[Path] = {token_file} if token_file else set()
    files = iter_source_files(project_dir, args.src, skip)
    findings: List[Dict[str, Any]] = []
    for fpath in files:
        findings.extend(scan_file(fpath, project_dir, banned_rules))

    if args.skip_motif_check:
        motif_report: Dict[str, Any] = {"declared_count": 0, "motif_dir_files": 0, "checked": [], "issues": []}
    else:
        declared = extract_declared_motifs(design_md if design_md.is_file() else None)
        motif_report = audit_motif_adoption(declared, files, project_dir)

    report: Dict[str, Any] = {
        "project_dir": project_dir.as_posix(),
        "token_file": token_file.relative_to(project_dir).as_posix() if token_file and token_file.is_relative_to(project_dir) else (token_file.as_posix() if token_file else None),
        "token_count": len(tokens),
        "scanned_files": len(files),
        "contrasts": contrasts,
        "contrast_failures": contrast_failures,
        "findings": findings,
        "motifs": motif_report,
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(render_markdown(report))

    if args.strict and (
        contrast_failures > 0
        or len(findings) > 0
        or len(motif_report["issues"]) > 0
        or token_file is None
    ):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
