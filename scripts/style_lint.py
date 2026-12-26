#!/usr/bin/env python3
"""Arknights UI style lint.

Checks generated CSS / HTML against the distilled style rules:
  1. RADIUS  - border-radius must be 0 / 50% / var(--ak-radius-pill)
  2. PALETTE - hex colors must come from assets/tokens.css primitives
  3. FONT    - font-family must use an approved stack
  4. EMOJI   - emoji in visible HTML text is flagged

Usage:
    python style_lint.py <file-or-dir> [--json]

Exit code 0 = clean, 1 = errors found.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
TOKENS_PATH = SKILL_DIR / "assets" / "tokens.css"
FACTIONS_PATH = SKILL_DIR / "assets" / "factions.css"
PALETTE_FILES = {"tokens.css", "factions.css"}

ALLOWED_RADIUS = {
    "0", "0px", "50%",
    "var(--ak-radius-none)", "var(--ak-radius-circle)", "var(--ak-radius-pill)",
}

APPROVED_FONT_KEYWORDS = (
    "Source Han Sans", "Noto Sans", "Microsoft YaHei", "PingFang", "Hiragino Sans",
    "Noto Serif SC", "Source Han Serif SC", "Songti SC", "SimSun", "serif",
    "Barlow Condensed", "Oswald", "DIN Condensed", "Arial Narrow",
    "JetBrains Mono", "IBM Plex Mono", "Consolas",
    "sans-serif", "monospace", "inherit",
)

HEX_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b")
EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F0FF]"
)
STYLE_BLOCK_RE = re.compile(r"<style[^>]*>(.*?)</style>", re.S | re.I)
INLINE_STYLE_RE = re.compile(r'style\s*=\s*"([^"]*)"', re.I)
TAG_RE = re.compile(r"<[^>]+>")
DECL_RE = re.compile(r"([a-zA-Z-]+)\s*:\s*([^;{}]+);?")


def load_palette(tokens_path: Path) -> set[str]:
    """Collect every hex literal defined in tokens.css and factions.css."""
    palette: set[str] = set()
    for p in (tokens_path, FACTIONS_PATH):
        if p.exists():
            text = p.read_text(encoding="utf-8")
            palette |= {h.upper() for h in HEX_RE.findall(text)}
    return palette


def norm_hex(h: str) -> str:
    h = h.upper()
    if len(h) == 4:  # #abc -> #AABBCC
        h = "#" + "".join(c * 2 for c in h[1:])
    return h


def line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def check_declarations(text: str, palette: set[str], base_line: int, source: str,
                       skip_palette: bool) -> list[dict]:
    issues: list[dict] = []
    for m in DECL_RE.finditer(text):
        prop = m.group(1).strip().lower()
        val = m.group(2).strip()
        line = base_line + line_of(text, m.start()) - 1

        if prop == "border-radius":
            parts = [p.strip() for p in val.split("/")]
            for part in parts:
                tokens = part.split()
                if not tokens or any(t not in ALLOWED_RADIUS for t in tokens):
                    issues.append({
                        "line": line, "rule": "RADIUS", "file": source,
                        "msg": f"border-radius '{val}' not allowed; use 0, 50% or var(--ak-radius-pill)",
                    })
                    break

        if prop == "font-family":
            if val.strip().startswith("var(--ak-font-"):
                continue
            if not any(k.lower() in val.lower() for k in APPROVED_FONT_KEYWORDS):
                issues.append({
                    "line": line, "rule": "FONT", "file": source,
                    "msg": f"font-family '{val}' uses no approved typeface",
                })

        if not skip_palette:
            for h in HEX_RE.findall(val):
                if norm_hex(h) not in palette:
                    issues.append({
                        "line": line, "rule": "PALETTE", "file": source,
                        "msg": f"hex color {h} is not a token primitive; use var(--ak-*)",
                    })
    return issues


def lint_css(path: Path, palette: set[str]) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    # strip comments but keep newlines so line numbers stay valid
    stripped = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    return check_declarations(stripped, palette, 1, str(path), skip_palette=path.name in PALETTE_FILES)


def lint_html(path: Path, palette: set[str]) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    issues: list[dict] = []

    for m in STYLE_BLOCK_RE.finditer(text):
        block = m.group(1)
        start_line = line_of(text, m.start(1))
        issues += check_declarations(block, palette, start_line, str(path), skip_palette=False)

    for m in INLINE_STYLE_RE.finditer(text):
        decls = m.group(1) + ";"
        issues += check_declarations(decls, palette, line_of(text, m.start()), str(path), skip_palette=False)

    # visible text only: drop <style>, <script>, tags
    visible = re.sub(r"<(style|script)[^>]*>.*?</\1>", "", text, flags=re.S | re.I)
    visible = TAG_RE.sub("", visible)
    for m in EMOJI_RE.finditer(visible):
        issues.append({
            "line": line_of(text, m.start()), "rule": "EMOJI", "file": str(path),
            "msg": f"emoji '{m.group(0)}' in UI copy; use geometric SVG/text instead",
        })
    return issues


def collect_targets(paths: list[str]) -> list[Path]:
    out: list[Path] = []
    for raw in paths:
        p = Path(raw).expanduser()
        if p.is_dir():
            out += sorted(x for x in p.rglob("*") if x.suffix.lower() in {".css", ".html", ".htm"})
        elif p.is_file():
            out.append(p)
        else:
            print(f"warning: path not found: {raw}", file=sys.stderr)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Lint CSS/HTML for Arknights UI style compliance")
    ap.add_argument("paths", nargs="+", help="files or directories to lint")
    ap.add_argument("--json", action="store_true", help="emit JSON report")
    ap.add_argument("--tokens", default=str(TOKENS_PATH), help="path to tokens.css")
    args = ap.parse_args()

    palette = load_palette(Path(args.tokens))
    if not palette:
        print(f"warning: no palette loaded from {args.tokens}", file=sys.stderr)

    targets = collect_targets(args.paths)
    all_issues: list[dict] = []
    for t in targets:
        if t.suffix.lower() == ".css":
            all_issues += lint_css(t, palette)
        else:
            all_issues += lint_html(t, palette)

    if args.json:
        print(json.dumps({"files": len(targets), "issues": all_issues}, ensure_ascii=False, indent=2))
    else:
        for i in all_issues:
            print(f"{i['file']}:{i['line']} [{i['rule']}] {i['msg']}")
        errors = len(all_issues)
        print(f"\nchecked {len(targets)} file(s), {errors} issue(s), palette {len(palette)} hex values")
    return 1 if all_issues else 0


if __name__ == "__main__":
    sys.exit(main())
