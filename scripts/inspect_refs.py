#!/usr/bin/env python3
"""
Phase 0 intake utility for pinterest-to-ui (pure Python 3 standard library).

Scans reference images (dimensions & aspect ratios), checks for existing
DESIGN.md / token files to prevent accidental overwrites, detects the project
frontend stack, and auto-discovers ui-ux-pro-max/scripts/search.py across
standard workspace and user-level agent skill directories.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import struct
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
if sys.stderr.encoding and sys.stderr.encoding.lower() != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
DEFAULT_REF_DIRS = ("refs", "references", "moodboard", "design-refs")


def read_image_dimensions(path: Path) -> Optional[Tuple[int, int]]:
    """Parse width and height from PNG, JPEG, GIF, or WebP headers without external libraries."""
    try:
        with path.open("rb") as f:
            head = f.read(32)
            if len(head) < 10:
                return None

            if head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
                w, h = struct.unpack(">II", head[16:24])
                return int(w), int(h)

            if head[:6] in (b"GIF87a", b"GIF89a"):
                w, h = struct.unpack("<HH", head[6:10])
                return int(w), int(h)

            if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
                chunk = head[12:16]
                if chunk == b"VP8 " and len(head) >= 30:
                    w, h = struct.unpack("<HH", head[26:30])
                    return int(w & 0x3FFF), int(h & 0x3FFF)
                if chunk == b"VP8L" and len(head) >= 25:
                    bits = struct.unpack("<I", head[21:25])[0]
                    w = (bits & 0x3FFF) + 1
                    h = ((bits >> 14) & 0x3FFF) + 1
                    return int(w), int(h)
                if chunk == b"VP8X" and len(head) >= 30:
                    w = int.from_bytes(head[24:27], "little") + 1
                    h = int.from_bytes(head[27:30], "little") + 1
                    return int(w), int(h)

            if head[:2] == b"\xff\xd8":
                f.seek(2)
                while True:
                    marker_prefix = f.read(1)
                    if not marker_prefix:
                        break
                    if marker_prefix != b"\xff":
                        continue
                    while True:
                        marker_type = f.read(1)
                        if not marker_type or marker_type != b"\xff":
                            break
                    if not marker_type:
                        break
                    code = marker_type[0]
                    if code in (0xD8, 0xD9) or 0xD0 <= code <= 0xD7 or code == 0x01:
                        continue
                    length_bytes = f.read(2)
                    if len(length_bytes) < 2:
                        break
                    seg_len = struct.unpack(">H", length_bytes)[0]
                    # SOF0..SOF15 markers (excluding DHT 0xC4, JPG 0xC8, DAC 0xCC) carry frame size.
                    if 0xC0 <= code <= 0xCF and code not in (0xC4, 0xC8, 0xCC):
                        sof = f.read(5)
                        if len(sof) == 5:
                            h, w = struct.unpack(">HH", sof[1:5])
                            return int(w), int(h)
                        break
                    if seg_len < 2:
                        break
                    f.seek(seg_len - 2, os.SEEK_CUR)
    except OSError:
        return None
    return None


def classify_aspect(width: int, height: int) -> str:
    if height == 0:
        return "unknown"
    ratio = width / height
    if ratio >= 1.35:
        return f"landscape ({ratio:.2f}:1)"
    if ratio <= 0.78:
        return f"portrait/full-page ({ratio:.2f}:1)"
    return f"square-ish ({ratio:.2f}:1)"


def collect_reference_images(project_dir: Path, explicit_refs: Optional[List[str]]) -> Tuple[Optional[str], List[Dict[str, Any]]]:
    files: List[Path] = []
    source_label: Optional[str] = None

    if explicit_refs:
        for raw in explicit_refs:
            target = Path(raw)
            if not target.is_absolute():
                target = (project_dir / target).resolve()
            if target.is_dir():
                source_label = source_label or str(target)
                files.extend(
                    sorted(p for p in target.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS)
                )
            elif target.is_file() and target.suffix.lower() in IMAGE_EXTENSIONS:
                source_label = source_label or "explicit-files"
                files.append(target)
    else:
        for candidate in DEFAULT_REF_DIRS:
            folder = project_dir / candidate
            if folder.is_dir():
                found = sorted(p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS)
                if found:
                    source_label = candidate
                    files = found
                    break

    seen = set()
    records: List[Dict[str, Any]] = []
    for img in files:
        resolved = img.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        dims = read_image_dimensions(resolved)
        try:
            rel_path = resolved.relative_to(project_dir.resolve()).as_posix()
        except ValueError:
            rel_path = resolved.as_posix()
        entry: Dict[str, Any] = {
            "path": rel_path,
            "size_kb": round(resolved.stat().st_size / 1024, 1),
        }
        if dims:
            entry["width"] = dims[0]
            entry["height"] = dims[1]
            entry["orientation"] = classify_aspect(dims[0], dims[1])
        records.append(entry)

    return source_label, records


def detect_existing_artifacts(project_dir: Path) -> List[str]:
    candidates = [
        project_dir / "DESIGN.md",
        project_dir / ".stitch" / "DESIGN.md",
        project_dir / "design-tokens.css",
        project_dir / "tokens.css",
        project_dir / "src" / "styles" / "design-tokens.css",
        project_dir / "app" / "design-tokens.css",
    ]
    found: List[str] = []
    for item in candidates:
        if item.is_file():
            found.append(item.relative_to(project_dir).as_posix())
    ds_dir = project_dir / "design-system"
    if ds_dir.is_dir():
        for master in sorted(ds_dir.glob("*/MASTER.md")):
            found.append(master.relative_to(project_dir).as_posix())
    return found


def detect_stack(project_dir: Path) -> Optional[str]:
    pkg_json = project_dir / "package.json"
    if pkg_json.is_file():
        try:
            pkg = json.loads(pkg_json.read_text(encoding="utf-8"))
            deps: Dict[str, Any] = {}
            for section in ("dependencies", "devDependencies", "peerDependencies"):
                val = pkg.get(section)
                if isinstance(val, dict):
                    deps.update(val)
            if "next" in deps:
                return "nextjs"
            if "nuxt" in deps:
                return "nuxtjs"
            if "@angular/core" in deps:
                return "angular"
            if "svelte" in deps or "@sveltejs/kit" in deps:
                return "svelte"
            if "astro" in deps:
                return "astro"
            if "vue" in deps:
                return "vue"
            if "react-native" in deps:
                return "react-native"
            if "react" in deps:
                if any(k.startswith("@radix-ui/") for k in deps) or (project_dir / "components.json").is_file():
                    return "shadcn"
                return "react"
            if "tailwindcss" in deps:
                return "html-tailwind"
        except (OSError, json.JSONDecodeError):
            pass

    if (project_dir / "pubspec.yaml").is_file():
        return "flutter"
    composer = project_dir / "composer.json"
    if composer.is_file():
        try:
            if "laravel/framework" in composer.read_text(encoding="utf-8"):
                return "laravel"
        except OSError:
            pass
    if any(project_dir.glob("*.html")):
        return "html-tailwind"
    return None


def iter_skills_json_entries(config_file: Path) -> List[Path]:
    paths: List[Path] = []
    if not config_file.is_file():
        return paths
    try:
        data = json.loads(config_file.read_text(encoding="utf-8"))
        for entry in data.get("entries", []):
            raw = entry.get("path") if isinstance(entry, dict) else None
            if not raw or not isinstance(raw, str):
                continue
            if raw.startswith("~/"):
                paths.append(Path.home() / raw[2:])
            else:
                p = Path(raw)
                paths.append(p if p.is_absolute() else (config_file.parent / p).resolve())
    except (OSError, json.JSONDecodeError):
        pass
    return paths


def discover_pro_max_search(project_dir: Path, explicit_dir: Optional[str]) -> Optional[Path]:
    """Locate ui-ux-pro-max/scripts/search.py dynamically without hardcoded user paths."""
    candidate_skill_dirs: List[Path] = []

    for custom in (explicit_dir, os.environ.get("UI_UX_PRO_MAX_DIR")):
        if custom:
            candidate_skill_dirs.append(Path(custom).expanduser())

    this_skill_dir = Path(__file__).resolve().parents[1]
    candidate_skill_dirs.append(this_skill_dir.parent / "ui-ux-pro-max")

    current = project_dir.resolve()
    for ancestor in [current, *current.parents]:
        for dot_root in (".agents", ".agent", ".claude", ".cursor", ".codex"):
            candidate_skill_dirs.append(ancestor / dot_root / "skills" / "ui-ux-pro-max")
            for extra_root in iter_skills_json_entries(ancestor / dot_root / "skills.json"):
                candidate_skill_dirs.append(extra_root / "ui-ux-pro-max")

    home = Path.home()
    home_skill_roots = [
        home / ".gemini" / "config" / "skills",
        home / ".gemini" / "antigravity" / "skills",
        home / ".agents" / "skills",
        home / ".claude" / "skills",
        home / ".cursor" / "skills",
        home / ".codex" / "skills",
    ]
    for extra_root in iter_skills_json_entries(home / ".gemini" / "config" / "skills.json"):
        home_skill_roots.append(extra_root)

    for root in home_skill_roots:
        candidate_skill_dirs.append(root / "ui-ux-pro-max")

    seen = set()
    for skill_dir in candidate_skill_dirs:
        try:
            resolved = skill_dir.resolve()
        except OSError:
            continue
        if resolved in seen:
            continue
        seen.add(resolved)
        script = resolved / "scripts" / "search.py"
        if script.is_file():
            return script
    return None


def build_report(
    project_dir: Path,
    explicit_refs: Optional[List[str]],
    explicit_pro_max: Optional[str],
) -> Dict[str, Any]:
    ref_source, images = collect_reference_images(project_dir, explicit_refs)
    existing = detect_existing_artifacts(project_dir)
    stack = detect_stack(project_dir)
    pro_max_script = discover_pro_max_search(project_dir, explicit_pro_max)

    mode = "visual-reference" if images else "no-local-refs-found"
    warnings: List[str] = []
    if len(images) > 6:
        warnings.append(
            f"Found {len(images)} reference images. Curating 2-5 cohesive images avoids conflicting visual signals."
        )
    if existing:
        warnings.append(
            "Existing design contract detected ("
            + ", ".join(existing)
            + "). Read existing files first; do not overwrite without explicit user approval."
        )

    commands: List[str] = []
    if pro_max_script:
        sp = pro_max_script.as_posix()
        if images:
            commands.append(f'python "{sp}" "accessibility focus forms navigation" --domain ux')
            commands.append(f'python "{sp}" "hero section visual hierarchy" --domain landing')
            if stack:
                commands.append(f'python "{sp}" "component architecture tokens responsive" --stack {stack}')
        else:
            commands.append(
                f'python "{sp}" "<product_type> <industry> <mood_keywords>" --design-system -p "<Project Name>"'
            )

    return {
        "project_dir": project_dir.resolve().as_posix(),
        "mode": mode,
        "reference_source": ref_source,
        "reference_count": len(images),
        "references": images,
        "existing_design_files": existing,
        "detected_stack": stack,
        "ui_ux_pro_max": {
            "available": pro_max_script is not None,
            "search_script": pro_max_script.as_posix() if pro_max_script else None,
            "recommended_queries": commands,
        },
        "warnings": warnings,
    }


def format_markdown(report: Dict[str, Any]) -> str:
    lines = ["## `pinterest-to-ui` Intake Report", ""]
    lines.append(f"- **Project root:** `{report['project_dir']}`")
    lines.append(f"- **Detected stack:** `{report['detected_stack'] or 'undetermined (ask user or inspect files)'}`")
    lines.append(f"- **Local reference images:** `{report['reference_count']}`" + (f" (from `{report['reference_source']}`)" if report["reference_source"] else " (check chat uploads if user attached images directly)"))
    lines.append(
        f"- **Existing design files:** `{', '.join(report['existing_design_files']) if report['existing_design_files'] else 'none'}`"
    )

    pm = report["ui_ux_pro_max"]
    if pm["available"]:
        lines.append(f"- **`ui-ux-pro-max` engine:** detected at `{pm['search_script']}`")
    else:
        lines.append("- **`ui-ux-pro-max` engine:** not installed (continuing in standalone mode using built-in references)")

    if report["references"]:
        lines.extend(["", "### Reference Images"])
        for idx, item in enumerate(report["references"], 1):
            dim_text = (
                f"{item['width']}x{item['height']} ({item['orientation']})"
                if "width" in item
                else "dimensions unreadable"
            )
            lines.append(f"{idx}. `{item['path']}` — {dim_text}, {item['size_kb']} KB")

    if report["warnings"]:
        lines.extend(["", "### Guardrail Warnings"])
        for w in report["warnings"]:
            lines.append(f"- {w}")

    if pm["recommended_queries"]:
        lines.extend(["", "### Recommended Selective `ui-ux-pro-max` Queries"])
        for cmd in pm["recommended_queries"]:
            lines.append(f"- `{cmd}`")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Phase 0 intake helper for pinterest-to-ui.")
    parser.add_argument("--project-dir", default=".", help="Target project root directory (default: current directory)")
    parser.add_argument(
        "--refs",
        nargs="*",
        default=None,
        help="Optional explicit reference folder(s) or image file path(s)",
    )
    parser.add_argument("--pro-max-dir", default=None, help="Optional explicit path to ui-ux-pro-max skill directory")
    parser.add_argument("--json", action="store_true", help="Print JSON output instead of Markdown")
    args = parser.parse_args()

    project_dir = Path(args.project_dir).expanduser().resolve()
    if not project_dir.is_dir():
        print(f"Error: project directory does not exist: {project_dir}", file=sys.stderr)
        return 2

    report = build_report(project_dir, args.refs, args.pro_max_dir)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(format_markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
