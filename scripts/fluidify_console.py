#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fluidify_console.py · 控制台流体适配转换器（规范见 references/14-fluid-console.md）

把控制台页面 <style> 里写死的 px 尺寸改成随视口宽度线性放大的 clamp()：

    N px  →  clamp( N px , N / 19.2 vw , N * cap px )        （基准 1920，cap 默认 1.75）

只改 <style> 内的声明；HTML / JS / 其它字节原样保留；输出 LF 换行。

用法：
    python scripts/fluidify_console.py in.html out.html
    python scripts/fluidify_console.py in.html out.html --cap 1.75 --base 1920 --floor 11 --no-banner

规则：
  1. 白名单属性（font-size / 间距 / 内边距 / 宽高 / 定位 / gap / flex / grid-template-* / 纯 px 自定义属性）里的 Npx（N >= 4）→ clamp
  2. 已有 clamp(Apx, Bvw, Cpx)（非 @media 内）按 1920 宽时的有效值 eff 重新定基：clamp(effpx, eff/19.2 vw, eff*cap px)
  3. grid-template-columns / grid-template-rows 里的 clamp：下限与 vw 斜率不变，只把上限抬到 cap*…… 见 GRID_CAP 说明（默认 ×2）
  4. font-size 低于 --floor 的值以 floor 为下限（默认 11px）
  5. 跳过：.boot* 加载层、SVG 内部规则（fill/stroke 或选择器含 svg）、@media 块内已有的 clamp、border/阴影/transform/clip-path 等非尺寸属性
"""
import argparse
import io
import os
import re
import sys

SKIP_PROPS = {
    "border", "border-top", "border-right", "border-bottom", "border-left",
    "border-width", "border-radius", "border-color", "border-style", "border-image",
    "outline", "outline-offset", "outline-color", "outline-width", "outline-style",
    "box-shadow", "text-shadow", "transform", "transform-origin", "clip-path",
    "background", "background-image", "background-position", "background-size",
    "background-repeat", "background-color", "backdrop-filter", "-webkit-backdrop-filter",
    "-webkit-mask-image", "mask-image", "mask-size", "mask-position", "mask-repeat",
    "stroke", "stroke-width", "stroke-dasharray", "stroke-linecap", "stroke-linejoin",
    "fill", "opacity", "z-index", "transition", "animation", "content", "cursor",
    "vertical-align", "font-family", "font-weight", "font-style", "letter-spacing",
    "color", "text-transform", "text-decoration", "white-space", "overflow",
    "text-overflow", "visibility", "pointer-events", "user-select",
    "flex-direction", "flex-wrap", "align-items", "justify-content", "text-align",
    "grid-template-areas", "aspect-ratio", "object-fit", "object-position",
}

ALLOW_PROPS = {
    "font-size", "line-height",
    "gap", "row-gap", "column-gap", "grid-gap",
    "padding", "padding-top", "padding-right", "padding-bottom", "padding-left",
    "margin", "margin-top", "margin-right", "margin-bottom", "margin-left",
    "height", "min-height", "max-height", "width", "min-width", "max-width",
    "top", "right", "bottom", "left", "inset", "scroll-margin-top",
    "flex", "flex-basis",
    "grid-template-columns", "grid-template-rows", "grid-auto-rows", "grid-auto-columns",
}

PX_RE = re.compile(r"(?<![\w.-])(\d*\.?\d+)px\b")
CLAMP_RE = re.compile(r"clamp\(\s*(\d*\.?\d+)px\s*,\s*(\d*\.?\d+)vw\s*,\s*(\d*\.?\d+)px\s*\)")
RULE_RE = re.compile(r"([^{}]+)\{([^{}]*)\}")
DECL_RE = re.compile(r"(?P<prop>(?:--)?[-a-zA-Z]+)\s*:\s*(?P<val>[^;{}]+?)(?=\s*[;}])")

BANNER = (
    "<style>\n"
    "/* ===== 流体适配层（references/14-fluid-console.md）：以 {base} 为基准宽度，字号 / 行距 / 内外边距 / 控件高度 / 侧栏宽度\n"
    "   随视口宽度按 clamp(基准, 基准÷{div} vw, 基准×{cap}) 线性放大，约 {cap_at}px 封顶；\n"
    "   中央可视化沿用本页原有 SVG 构图，只随栏宽等比缩放，不再挤占两侧信息栏；小屏（≤{base}）保持原设计尺寸，微字 9–10px 抬到 {floor}px 下限。 ===== */"
)


def fmt(x):
    s = ("%.4f" % x).rstrip("0").rstrip(".")
    return s if s not in ("", "-0") else "0"


class Fluidifier:
    def __init__(self, cap=1.75, base=1920.0, floor=11.0, grid_cap=2.0):
        self.cap = cap
        self.base = base
        self.floor = floor
        self.grid_cap = grid_cap
        self.stats = {"px": 0, "clamp_rebased": 0, "grid": 0, "floor": 0}

    def fluid(self, n, floor=0.0):
        if n < 4:
            return None
        if floor and n < floor:
            self.stats["floor"] += 1
            n = float(floor)
        return "clamp(%spx,%svw,%spx)" % (fmt(n), fmt(n * 100.0 / self.base), fmt(n * self.cap))

    def decl(self, prop, val, in_media):
        if prop.startswith("--"):
            m = re.fullmatch(r"\s*(\d*\.?\d+)px\s*", val)
            if m:
                f = self.fluid(float(m.group(1)))
                if f:
                    self.stats["px"] += 1
                    return " " + f
            return None
        if prop in SKIP_PROPS or prop not in ALLOW_PROPS:
            return None

        if "clamp(" in val:
            if in_media:
                return None

            def rebase(m):
                a, b, c = map(float, m.groups())
                if prop in ("grid-template-columns", "grid-template-rows"):
                    self.stats["grid"] += 1
                    return "clamp(%spx,%svw,%spx)" % (fmt(a), fmt(b), fmt(c * self.grid_cap))
                eff = min(max(a, b * self.base / 100.0), c)
                if prop == "font-size" and eff < self.floor:
                    eff = float(self.floor)
                self.stats["clamp_rebased"] += 1
                return "clamp(%spx,%svw,%spx)" % (fmt(eff), fmt(eff * 100.0 / self.base), fmt(eff * self.cap))

            out = CLAMP_RE.sub(rebase, val)
            return out if out != val else None

        def repl(m):
            f = self.fluid(float(m.group(1)), self.floor if prop == "font-size" else 0.0)
            if not f:
                return m.group(0)
            self.stats["px"] += 1
            return f

        out = PX_RE.sub(repl, val)
        return out if out != val else None

    def process_css(self, css):
        skip_spans = []
        for m in RULE_RE.finditer(css):
            sel, body = m.group(1), m.group(2)
            svgish = ("fill:" in body) or ("stroke" in body) or ("svg" in sel)
            if svgish or "boot" in sel:
                skip_spans.append((m.start(), m.end()))

        media_spans = []
        for m in re.finditer(r"@media[^{]*\{", css):
            i = m.end() - 1
            depth = 0
            j = i
            while j < len(css):
                if css[j] == "{":
                    depth += 1
                elif css[j] == "}":
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            media_spans.append((m.start(), j + 1))

        def inside(pos, spans):
            for a, b in spans:
                if a <= pos < b:
                    return True
            return False

        pieces = []
        last = 0
        for m in DECL_RE.finditer(css):
            prop = m.group("prop").lower()
            val = m.group("val")
            if inside(m.start(), skip_spans):
                continue
            prev = m.start() - 1
            while prev >= 0 and css[prev] in " \t\r\n":
                prev -= 1
            if prev < 0 or css[prev] not in "{;":
                continue
            new = self.decl(prop, val, inside(m.start(), media_spans))
            if new is None:
                continue
            pieces.append(css[last:m.start("val")])
            pieces.append(new)
            last = m.end("val")
        pieces.append(css[last:])
        return "".join(pieces)


def convert(src, dst, cap=1.75, base=1920.0, floor=11.0, banner=True):
    s = io.open(src, encoding="utf-8", newline="").read().replace("\r\n", "\n")
    a = s.index("<style>")
    a_end = a + len("<style>")
    b = s.index("</style>", a_end)
    f = Fluidifier(cap=cap, base=base, floor=floor)
    new_css = f.process_css(s[a_end:b])
    if banner:
        head = BANNER.format(
            base=int(base), div=fmt(base / 100.0).rstrip("0").rstrip("."), cap=fmt(cap).rstrip("0").rstrip("."),
            cap_at=int(round(base * cap)), floor=int(floor),
        )
        new_css = "\n" + head + new_css
    out = s[:a_end] + new_css + s[b:]
    io.open(dst, "w", encoding="utf-8", newline="\n").write(out)
    return f.stats


def main(argv=None):
    ap = argparse.ArgumentParser(description="控制台流体适配转换器（references/14-fluid-console.md）")
    ap.add_argument("src", help="输入 HTML")
    ap.add_argument("dst", help="输出 HTML（建议另存新文件，确认后再替换原件）")
    ap.add_argument("--cap", type=float, default=1.75, help="封顶倍数，默认 1.75（3360px 封顶）")
    ap.add_argument("--base", type=float, default=1920.0, help="基准宽度 px，默认 1920")
    ap.add_argument("--floor", type=float, default=11.0, help="font-size 下限 px，默认 11（0 = 关闭）")
    ap.add_argument("--no-banner", action="store_true", help="不在 <style> 开头加说明注释")
    a = ap.parse_args(argv)
    if os.path.abspath(a.src) == os.path.abspath(a.dst):
        sys.exit("拒绝覆盖源文件：请把输出写到新路径，确认后再替换原件。")
    st = convert(a.src, a.dst, cap=a.cap, base=a.base, floor=a.floor, banner=not a.no_banner)
    print("fluidify: %s -> %s" % (a.src, a.dst))
    print("  px->clamp %(px)d | clamp rebased %(clamp_rebased)d | grid columns %(grid)d | floor-bumped %(floor)d" % st)
    print("  下一步：人工看 refs/14 第 5 节特例（vh 定高面板 / 早已封顶的顶栏变量），再跑 scripts/fluid_audit.py 验收。")


if __name__ == "__main__":
    main()
