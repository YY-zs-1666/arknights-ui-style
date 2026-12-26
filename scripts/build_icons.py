#!/usr/bin/env python3
"""Build the Arknights-style common UI icon set.

Outputs (relative to the skill root):
  assets/icons/<name>.svg      48 standalone 24x24 icons (currentColor)
  assets/icons/sprite.svg      symbol sprite for inline embedding
  assets/icons/icons.css       .ak-icon utilities
  assets/icons/preview.html    self-contained preview (inline sprite)

Run: python scripts/build_icons.py
"""
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "icons"


def _fmt(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"


def gear_path(cx=12, cy=12, r_out=9.8, r_in=7.0, teeth=8, tooth_w=9, valley_w=15):
    pts = []
    for i in range(teeth):
        a = i * 360 / teeth
        for ang, r in ((a - valley_w, r_in), (a - tooth_w, r_out), (a + tooth_w, r_out), (a + valley_w, r_in)):
            rad = math.radians(ang - 90)
            pts.append((cx + r * math.cos(rad), cy + r * math.sin(rad)))
    return _fmt(pts)


def star_path(cx=12, cy=12.8, r_out=8.8, r_in=3.9, points=5):
    pts = []
    for i in range(points * 2):
        ang = math.radians(-90 + i * 180 / points)
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return _fmt(pts)


F = 'fill="currentColor" stroke="none"'

# key, 中文, English, inner SVG
ICONS = [
    # --- navigation ---
    ("back", "返回", "BACK", '<path d="M20 12H4"/><path d="M10 6L4 12L10 18"/>'),
    ("forward", "前进", "FORWARD", '<path d="M4 12H20"/><path d="M14 6L20 12L14 18"/>'),
    ("home", "首页", "HOME", '<path d="M3 11L12 3L21 11"/><path d="M5 10V21H19V10"/><path d="M10 21V15H14V21"/>'),
    ("user", "我的", "PROFILE", '<path d="M12 4.5L15 6.5V9.5L12 11.5L9 9.5V6.5Z"/><path d="M4 21V19L9 15H15L20 19V21Z"/>'),
    ("menu", "菜单", "MENU", '<path d="M4 6H20"/><path d="M4 12H20"/><path d="M4 18H20"/>'),
    ("close", "关闭", "CLOSE", '<path d="M5 5L19 19"/><path d="M19 5L5 19"/>'),
    ("more", "更多", "MORE", f'<rect x="4" y="10" width="4" height="4" {F}/><rect x="10" y="10" width="4" height="4" {F}/><rect x="16" y="10" width="4" height="4" {F}/>'),
    ("search", "搜索", "SEARCH", '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>'),
    ("settings", "设置", "SETTINGS", f'<path d="{gear_path()}"/><circle cx="12" cy="12" r="2.8"/>'),
    ("bell", "通知", "NOTICE", '<path d="M5 18V11A7 7 0 0 1 19 11V18L21 20H3Z"/><path d="M10 21H14"/>'),
    ("mail", "消息", "MAIL", '<rect x="3" y="5" width="18" height="14"/><path d="M3 6L12 13L21 6"/>'),
    ("calendar", "日历", "CALENDAR", f'<rect x="3" y="5" width="18" height="16"/><path d="M3 10H21"/><path d="M8 3V7"/><path d="M16 3V7"/><rect x="7" y="13" width="2" height="2" {F}/><rect x="11" y="13" width="2" height="2" {F}/><rect x="15" y="13" width="2" height="2" {F}/><rect x="7" y="17" width="2" height="2" {F}/><rect x="11" y="17" width="2" height="2" {F}/>'),
    ("grid", "应用", "APPS", '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/>'),
    ("list", "列表", "LIST", f'<rect x="3" y="4.5" width="3" height="3" {F}/><rect x="3" y="10.5" width="3" height="3" {F}/><rect x="3" y="16.5" width="3" height="3" {F}/><path d="M9 6H21"/><path d="M9 12H21"/><path d="M9 18H21"/>'),
    # --- actions ---
    ("plus", "新增", "ADD", '<path d="M12 5V19"/><path d="M5 12H19"/>'),
    ("minus", "减少", "REMOVE", '<path d="M5 12H19"/>'),
    ("check", "完成", "CONFIRM", '<path d="M4 12L10 18L20 6"/>'),
    ("edit", "编辑", "EDIT", '<path d="M4 20V16L16 4L20 8L8 20Z"/><path d="M14 6L18 10"/>'),
    ("delete", "删除", "DELETE", '<path d="M4 7H20"/><path d="M9 7V4H15V7"/><path d="M6 7L7 21H17L18 7"/><path d="M10 11V17"/><path d="M14 11V17"/>'),
    ("download", "下载", "DOWNLOAD", '<path d="M12 3V16"/><path d="M7 11L12 16L17 11"/><path d="M4 19V21H20V19"/>'),
    ("upload", "上传", "UPLOAD", '<path d="M12 16V3"/><path d="M7 8L12 3L17 8"/><path d="M4 19V21H20V19"/>'),
    ("share", "分享", "SHARE", '<rect x="16" y="3" width="4" height="4"/><rect x="4" y="10" width="4" height="4"/><rect x="16" y="17" width="4" height="4"/><path d="M8 12L16 5.5"/><path d="M8 12L16 18.5"/>'),
    ("copy", "复制", "COPY", '<rect x="8" y="8" width="12" height="12"/><path d="M16 8V4H4V16H8"/>'),
    ("refresh", "刷新", "REFRESH", '<path d="M21 4V10H15"/><path d="M19.5 14.7A8 8 0 1 1 17.7 6.3L21 10"/>'),
    ("filter", "筛选", "FILTER", '<path d="M3 4H21L14 12V20L10 18V12Z"/>'),
    ("sort", "排序", "SORT", '<path d="M8 4V20"/><path d="M4 8L8 4L12 8"/><path d="M16 20V4"/><path d="M12 16L16 20L20 16"/>'),
    ("external", "外链", "OPEN", '<path d="M10 5H4V20H19V14"/><path d="M14 4H20V10"/><path d="M20 4L11 13"/>'),
    ("fullscreen", "全屏", "FULLSCREEN", '<path d="M4 9V4H9"/><path d="M15 4H20V9"/><path d="M20 15V20H15"/><path d="M9 20H4V15"/>'),
    ("logout", "退出", "SIGN OUT", '<path d="M10 4H4V20H10"/><path d="M9 12H21"/><path d="M17 8L21 12L17 16"/>'),
    ("scan", "扫描", "SCAN", '<path d="M3 8V3H8"/><path d="M16 3H21V8"/><path d="M21 16V21H16"/><path d="M8 21H3V16"/><path d="M6 12H18"/>'),
    ("drag", "拖拽", "DRAG", f'<rect x="5" y="8" width="2" height="2" {F}/><rect x="11" y="8" width="2" height="2" {F}/><rect x="17" y="8" width="2" height="2" {F}/><rect x="5" y="14" width="2" height="2" {F}/><rect x="11" y="14" width="2" height="2" {F}/><rect x="17" y="14" width="2" height="2" {F}/>'),
    # --- objects & status ---
    ("star", "收藏", "FAVORITE", f'<path d="{star_path()}"/>'),
    ("eye", "查看", "VIEW", '<path d="M2 12L12 5L22 12L12 19Z"/><circle cx="12" cy="12" r="3"/>'),
    ("lock", "锁定", "LOCK", f'<rect x="5" y="10" width="14" height="11"/><path d="M8 10V7A4 4 0 0 1 16 7V10"/><rect x="11" y="14" width="2" height="3" {F}/>'),
    ("warning", "警告", "WARNING", f'<path d="M12 3L22 20H2Z"/><path d="M12 9V14"/><rect x="11" y="16" width="2" height="2" {F}/>'),
    ("info", "信息", "INFO", f'<path d="M12 2.5L21 7.5V16.5L12 21.5L3 16.5V7.5Z"/><path d="M12 11V17"/><rect x="11" y="7" width="2" height="2" {F}/>'),
    ("help", "帮助", "HELP", f'<path d="M12 2.5L21 7.5V16.5L12 21.5L3 16.5V7.5Z"/><path d="M9.1 9A3 3 0 0 1 14.9 10C14.9 12 12 13 12 13"/><rect x="11" y="16.5" width="2" height="2" {F}/>'),
    ("clock", "时间", "TIME", '<circle cx="12" cy="12" r="9"/><path d="M12 7V12L16 14"/>'),
    ("location", "定位", "LOCATION", f'<path d="M12 21L5 12V8L12 3L19 8V12Z"/><rect x="10" y="9" width="4" height="4" {F}/>'),
    ("shield", "安全", "SECURITY", '<path d="M12 3L20 6V12L12 21L4 12V6Z"/><path d="M8.5 12L11 14.5L15.5 9.5"/>'),
    ("file", "文件", "FILE", '<path d="M6 3H14L20 9V21H6Z"/><path d="M14 3V9H20"/>'),
    ("folder", "文件夹", "FOLDER", '<path d="M3 6H9L11 8H21V20H3Z"/>'),
    ("chart", "数据", "CHART", '<path d="M3 20H21"/><path d="M6 20V13"/><path d="M12 20V5"/><path d="M18 20V10"/>'),
    ("play", "开始", "PLAY", f'<path d="M7 4L20 12L7 20Z" {F}/>'),
    ("pause", "暂停", "PAUSE", f'<rect x="6" y="4" width="4" height="16" {F}/><rect x="14" y="4" width="4" height="16" {F}/>'),
    ("tag", "标签", "TAG", f'<path d="M3 4H11L21 14L14 21L4 11Z"/><rect x="7" y="7" width="2" height="2" {F}/>'),
    ("image", "图片", "IMAGE", f'<rect x="3" y="4" width="18" height="16"/><path d="M4 17L9 12L13 16L16 13L20 17"/><rect x="15" y="7" width="2" height="2" {F}/>'),
    ("bookmark", "书签", "BOOKMARK", '<path d="M6 3H18V21L12 17L6 21Z"/>'),
]

FACTIONS = [
    ("rhodes-island", "罗德岛"), ("rhine-lab", "莱茵生命"), ("penguin-logistics", "企鹅物流"),
    ("columbia", "哥伦比亚"), ("blacksteel", "黑钢国际"), ("victoria", "维多利亚"),
    ("rim-billiton", "雷姆必拓"), ("karlan-trade", "喀兰贸易"), ("siracusa", "叙拉古"),
    ("higashi", "东国"), ("kjerag", "谢拉格"), ("minos", "米诺斯"),
    ("kazimierz", "卡西米尔"), ("leithanien", "莱塔尼亚"), ("laterano", "拉特兰"),
    ("yan", "大炎"), ("sui", "岁家"), ("babel", "巴别塔"),
    ("iberia", "伊比利亚"), ("ursus", "乌萨斯"), ("sami", "萨米"),
    ("sargon", "萨尔贡"), ("aegir", "阿戈尔"),
]

BASE_ATTRS = 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square" stroke-linejoin="miter"'


def symbol_body(key):
    return f'<symbol id="ak-icon-{key}" viewBox="0 0 24 24" {BASE_ATTRS}>{body}</symbol>'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    symbols = []
    for key, zh, en, body in ICONS:
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" '
            f'role="img" aria-label="{zh} {en}" {BASE_ATTRS}>{body}</svg>\n'
        )
        (OUT / f"{key}.svg").write_text(svg, encoding="utf-8")
        symbols.append(f'  <symbol id="ak-icon-{key}" viewBox="0 0 24 24" {BASE_ATTRS}>{body}</symbol>')

    sprite = (
        '<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">\n'
        + "\n".join(symbols)
        + "\n</svg>\n"
    )
    (OUT / "sprite.svg").write_text(sprite, encoding="utf-8")

    css = """/* Arknights UI Style — icon utilities (24x24 line icons, currentColor) */
.ak-icon {
  width: 1.25em;
  height: 1.25em;
  display: inline-block;
  vertical-align: -0.25em;
  flex: none;
  color: inherit;
}
.ak-icon--16 { width: 16px; height: 16px; }
.ak-icon--20 { width: 20px; height: 20px; }
.ak-icon--24 { width: 24px; height: 24px; }
.ak-icon--32 { width: 32px; height: 32px; }
.ak-icon--muted { color: var(--ak-text-secondary); }
.ak-icon--accent { color: var(--ak-accent); }
.ak-icon--inverse { color: var(--ak-text-inverse); }
"""
    (OUT / "icons.css").write_text(css, encoding="utf-8")

    # ---------- preview.html ----------
    options = "\n".join(
        f'        <option value="{k}"{" selected" if k == "rhodes-island" else ""}>{zh} · {k}</option>'
        for k, zh in FACTIONS
    )
    cards = "\n".join(
        f'      <div class="cell" title="{zh} · {key}">'
        f'<svg class="ico" aria-hidden="true"><use href="#ak-icon-{key}"/></svg>'
        f'<span class="zh">{zh}</span><span class="en">{en}</span></div>'
        for key, zh, en, _ in ICONS
    )
    sprite_inline = "\n".join(symbols)

    html = """<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>常用图标集 · 明日方舟 UI 风格</title>
  <link rel="stylesheet" href="../tokens.css">
  <link rel="stylesheet" href="../factions.css">
  <style>
    :root { --pv-bg: var(--ak-bg-page); --pv-panel: var(--ak-bg-panel); --pv-text: var(--ak-text-primary); --pv-muted: var(--ak-text-secondary); --pv-line: var(--ak-border-hairline); }
    body.dark { --pv-bg: var(--ak-bg-page-dark); --pv-panel: var(--ak-bg-panel-dark); --pv-text: var(--ak-text-inverse); --pv-muted: var(--ak-text-inverse-muted); --pv-line: var(--ak-border-inverse); }
    * { box-sizing: border-box; }
    body { margin: 0; background: var(--pv-bg); color: var(--pv-text); font-family: var(--ak-font-sans); transition: background 160ms ease, color 160ms ease; }
    .wrap { max-width: 1200px; margin: 0 auto; padding: 24px; }
    .bar { display: flex; align-items: flex-end; justify-content: space-between; gap: 16px; flex-wrap: wrap; padding-bottom: 16px; border-bottom: 1px solid var(--pv-line); }
    .micro { font-size: 10px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--pv-muted); font-weight: 500; }
    h1 { margin: 6px 0 0; font-size: 32px; line-height: 1.1; font-weight: 800; letter-spacing: -0.01em; }
    h1 span { font-family: var(--ak-font-mono); font-size: 14px; color: var(--ak-accent); margin-left: 8px; vertical-align: middle; }
    h2 { margin: 0; font-size: 16px; font-weight: 700; }
    .controls { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
    select, .btn { height: 34px; padding: 0 12px; border: 1px solid var(--pv-line); background: var(--pv-panel); color: var(--pv-text); font: inherit; font-size: 13px; border-radius: 0; cursor: pointer; }
    select:focus-visible, .btn:focus-visible { outline: 2px solid var(--ak-accent); outline-offset: 2px; }
    .btn:hover, select:hover { border-color: var(--ak-accent); }
    section { margin-top: 24px; padding: 20px; background: var(--pv-panel); border: 1px solid var(--pv-line); box-shadow: 3px 3px 0 rgba(0,0,0,0.12); }
    .sec-head { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; padding-bottom: 12px; margin-bottom: 16px; border-bottom: 1px solid var(--pv-line); }
    .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(112px, 1fr)); gap: 8px; }
    .cell { display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 14px 6px 10px; border: 1px solid transparent; background: transparent; cursor: default; }
    .cell:hover { border-color: var(--ak-accent); background: var(--ak-accent-soft); }
    .cell:hover .ico { color: var(--ak-accent); }
    .ico { width: 24px; height: 24px; display: block; color: var(--pv-text); }
    .zh { font-size: 12px; line-height: 1.2; }
    .en { font-size: 9px; letter-spacing: 0.12em; color: var(--pv-muted); }
    .sizes { display: flex; align-items: flex-end; gap: 24px; flex-wrap: wrap; padding-bottom: 16px; border-bottom: 1px solid var(--pv-line); }
    .size-item { display: flex; flex-direction: column; align-items: center; gap: 6px; }
    .size-item .ico { color: var(--pv-text); }
    .size-item .lbl { font-size: 10px; color: var(--pv-muted); font-family: var(--ak-font-mono); }
    .states { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; padding-top: 16px; }
    .sbtn { display: inline-flex; align-items: center; gap: 8px; height: 36px; padding: 0 12px; border: 1px solid var(--pv-line); background: transparent; color: var(--pv-text); font: inherit; font-size: 13px; cursor: pointer; }
    .sbtn .ico { width: 18px; height: 18px; }
    .sbtn:hover { border-color: var(--ak-accent); color: var(--ak-accent); }
    .sbtn.is-active { background: var(--ak-accent); border-color: var(--ak-accent); color: var(--ak-accent-contrast); }
    .sbtn.is-disabled { opacity: 0.4; cursor: not-allowed; }
    .sbtn.is-ghost { border-color: transparent; }
    .ctx { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 10px 12px; margin-top: 16px; border: 1px solid var(--pv-line); background: var(--pv-bg); }
    .ctx-left { display: flex; align-items: center; gap: 10px; }
    .ctx-title { font-size: 14px; font-weight: 700; }
    .ctx .ico { width: 20px; height: 20px; }
    .iconbtn { width: 34px; height: 34px; display: inline-flex; align-items: center; justify-content: center; border: 1px solid transparent; background: transparent; color: var(--pv-text); cursor: pointer; }
    .iconbtn:hover { border-color: var(--ak-accent); color: var(--ak-accent); background: var(--ak-accent-soft); }
    .nav { display: flex; gap: 4px; margin-top: 12px; border-top: 1px solid var(--pv-line); }
    .nav a { flex: 1; display: flex; flex-direction: column; align-items: center; gap: 4px; padding: 10px 4px; color: var(--pv-muted); text-decoration: none; font-size: 11px; border-top: 2px solid transparent; }
    .nav a.is-active { color: var(--ak-accent); border-top-color: var(--ak-accent); }
    .note { margin-top: 16px; font-size: 12px; line-height: 1.7; color: var(--pv-muted); }
    code { font-family: var(--ak-font-mono); font-size: 11px; background: var(--ak-accent-soft); padding: 1px 4px; }
  </style>
</head>
<body data-ak-faction="rhodes-island">
  <div class="wrap">
    <header class="bar">
      <div>
        <div class="micro">ARKNIGHTS UI STYLE / ICON SET</div>
        <h1>常用图标 <span>__COUNT__ / 24×24</span></h1>
      </div>
      <div class="controls">
        <label class="micro" for="faction">FACTION</label>
        <select id="faction">
__OPTIONS__
        </select>
        <button class="btn" id="theme" type="button">深色 / 浅色</button>
      </div>
    </header>

    <section>
      <div class="sec-head">
        <h2>24 px 网格</h2>
        <span class="micro">STROKE 2 · SQUARE CAP · MITER · CURRENTCOLOR</span>
      </div>
      <div class="grid">
__CARDS__
      </div>
    </section>

    <section>
      <div class="sec-head">
        <h2>尺寸与状态</h2>
        <span class="micro">16 / 20 / 24 / 32 / 48</span>
      </div>
      <div class="sizes">
        <div class="size-item"><svg class="ico" style="width:16px;height:16px"><use href="#ak-icon-home"/></svg><span class="lbl">16</span></div>
        <div class="size-item"><svg class="ico" style="width:20px;height:20px"><use href="#ak-icon-home"/></svg><span class="lbl">20</span></div>
        <div class="size-item"><svg class="ico" style="width:24px;height:24px"><use href="#ak-icon-home"/></svg><span class="lbl">24</span></div>
        <div class="size-item"><svg class="ico" style="width:32px;height:32px"><use href="#ak-icon-home"/></svg><span class="lbl">32</span></div>
        <div class="size-item"><svg class="ico" style="width:48px;height:48px"><use href="#ak-icon-home"/></svg><span class="lbl">48</span></div>
      </div>
      <div class="states">
        <button class="sbtn is-ghost" type="button"><svg class="ico"><use href="#ak-icon-back"/></svg>默认</button>
        <button class="sbtn" type="button"><svg class="ico"><use href="#ak-icon-edit"/></svg>悬停</button>
        <button class="sbtn is-active" type="button"><svg class="ico"><use href="#ak-icon-check"/></svg>选中</button>
        <button class="sbtn is-disabled" type="button" disabled><svg class="ico"><use href="#ak-icon-download"/></svg>禁用</button>
      </div>
      <div class="ctx">
        <div class="ctx-left">
          <button class="iconbtn" type="button" aria-label="返回"><svg class="ico"><use href="#ak-icon-back"/></svg></button>
          <span class="ctx-title">仓储总览</span>
          <span class="micro">WAREHOUSE / 07</span>
        </div>
        <div class="ctx-left">
          <button class="iconbtn" type="button" aria-label="搜索"><svg class="ico"><use href="#ak-icon-search"/></svg></button>
          <button class="iconbtn" type="button" aria-label="更多"><svg class="ico"><use href="#ak-icon-more"/></svg></button>
        </div>
      </div>
      <nav class="nav" aria-label="示例导航">
        <a href="#" class="is-active"><svg class="ico"><use href="#ak-icon-home"/></svg>首页</a>
        <a href="#"><svg class="ico"><use href="#ak-icon-mail"/></svg>消息</a>
        <a href="#"><svg class="ico"><use href="#ak-icon-user"/></svg>我的</a>
      </nav>
      <p class="note">
        用法：独立文件 <code>assets/icons/&lt;name&gt;.svg</code>，或内联 sprite：<code>&lt;svg class="ak-icon"&gt;&lt;use href="sprite.svg#ak-icon-back"/&gt;&lt;/svg&gt;</code>；
        图标一律 <code>currentColor</code>，换阵营只需切 <code>data-ak-faction</code>。这是按方舟几何语言重绘的原创图标，不复制官方素材。
      </p>
    </section>
  </div>

  <svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">
__SPRITE__
  </svg>

  <script>
    const body = document.body;
    document.getElementById('faction').addEventListener('change', (e) => {
      body.setAttribute('data-ak-faction', e.target.value);
    });
    document.getElementById('theme').addEventListener('click', () => {
      body.classList.toggle('dark');
    });
  </script>
</body>
</html>
"""
    html = (
        html.replace("__OPTIONS__", options)
        .replace("__CARDS__", cards)
        .replace("__SPRITE__", sprite_inline)
        .replace("__COUNT__", str(len(ICONS)))
    )
    (OUT / "preview.html").write_text(html, encoding="utf-8")
    print(f"built {len(ICONS)} icons -> {OUT}")


if __name__ == "__main__":
    main()
