#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fluid_audit.py · 控制台流体适配量化验收（规范见 references/14-fluid-console.md）

对一份控制台页面 HTML，在指定视口宽度下用无头 Edge / Chrome 渲染并测量：
  · 中位 / p25 / p90 字号（按字符数加权，排除 SVG 内 <text>）
  · 小于 11px 的文字占比
  · 中央主可视化占屏宽（最大 SVG 或 0.3–0.92 视口宽、>15% 视口高的最宽内容块）
  · 页面整体是否溢出（scrollWidth/scrollHeight vs 视口）
  · 被裁切的容器清单（overflow:hidden/auto 且内容更大，排除 sr-only）
并给出 PASS / FAIL。

用法：
    python scripts/fluid_audit.py <file.html>                     # 默认 1920,2560 两挡
    python scripts/fluid_audit.py <file.html> --widths 1920,1440,2560,3840
    python scripts/fluid_audit.py <file.html> --json out.json --keep

探针只注入到同目录的临时副本（<name>.__fluid_audit__.html），跑完即删；源文件不会被修改。
"""
import argparse
import html as html_mod
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

STYLE = ('<style id="__audit_style">.boot{display:none!important}'
         '*,*::before,*::after{animation:none!important;transition:none!important}</style></head>')

PROBE = r'''<script id="__audit_probe">
(function(){
  function collect(){
    var old = document.getElementById('__stats'); if (old) old.parentNode.removeChild(old);
    var out = {vw: window.innerWidth, vh: window.innerHeight, sw: document.documentElement.scrollWidth, sh: document.documentElement.scrollHeight, items: [], blocks: [], vecs: [], clip: []};
    var all = document.querySelectorAll('body *');
    var vpArea = window.innerWidth * window.innerHeight;
    for (var i=0;i<all.length;i++){
      var el = all[i];
      if (el.closest('[id="__audit_probe"]') || el.id === '__stats') continue;
      var cs = getComputedStyle(el);
      if (cs.display==='none' || cs.visibility==='hidden') continue;
      var r = el.getBoundingClientRect();
      if (r.width===0 || r.height===0) continue;
      var cls = (el.className && typeof el.className==='string') ? el.className.trim().split(/\s+/).join('.') : '';
      var t = el.tagName.toLowerCase() + (cls ? '.'+cls : '');
      if (el.tagName==='svg' || el.tagName==='CANVAS'){
        out.vecs.push({t:t, w:Math.round(r.width), h:Math.round(r.height)});
        continue;
      }
      if (el.closest('svg')){
        if (el.tagName==='text' || el.tagName==='tspan'){
          var tt = (el.textContent||'').trim();
          if (tt) out.items.push({t:'text', fs: parseFloat(cs.fontSize), n: tt.length, svg:1});
        }
        continue;
      }
      if (['span','a','b','i','em','small','br','option','strong','code','time','dt','dd'].indexOf(el.tagName.toLowerCase())<0 && r.width*r.height > vpArea*0.04){
        out.blocks.push({t:t, w:Math.round(r.width), h:Math.round(r.height)});
      }
      var txt = '';
      for (var j=0;j<el.childNodes.length;j++){ if (el.childNodes[j].nodeType===3) txt += el.childNodes[j].textContent; }
      txt = txt.trim();
      if (!txt) continue;
      out.items.push({t:t, fs: parseFloat(cs.fontSize), n: txt.length});
      if (cs.overflowX === 'hidden' && el.scrollWidth > el.clientWidth + 4 && cls.indexOf('sr-only')<0 && el.tagName!=='SPAN'){
        out.clip.push(t + ' ' + el.scrollWidth + '/' + el.clientWidth);
      }
    }
    var pre = document.createElement('pre'); pre.id='__stats'; pre.textContent = JSON.stringify(out);
    document.body.appendChild(pre);
  }
  collect();
  if (document.readyState !== 'complete') window.addEventListener('load', collect);
})();
</script></body>'''

CANDIDATES = [
    os.environ.get("FLUID_AUDIT_BROWSER", ""),
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]


def find_browser():
    for c in CANDIDATES:
        if c and os.path.isfile(c):
            return c
    for name in ("msedge", "microsoft-edge", "google-chrome", "chromium", "chromium-browser", "chrome"):
        p = shutil.which(name)
        if p:
            return p
    return None


def pct(sorted_vals, p):
    if not sorted_vals:
        return 0.0
    return sorted_vals[min(len(sorted_vals) - 1, max(0, int(round((len(sorted_vals) - 1) * p))))]


def load_dom(path):
    raw = open(path, "rb").read().decode("utf-8", "replace")
    idx = raw.rfind('<pre id="__stats">')
    if idx < 0:
        return None
    end = raw.find("</pre>", idx)
    return json.loads(html_mod.unescape(raw[idx + len('<pre id="__stats">'):end]))


def audit_one(browser, html_path, width, height, keep=False):
    src = open(html_path, "rb").read().decode("utf-8", "replace")
    if "</head>" not in src or "</body>" not in src:
        raise RuntimeError("缺少 </head> 或 </body>：" + html_path)
    probe_html = src.replace("</head>", STYLE, 1).replace("</body>", PROBE, 1)
    folder = os.path.dirname(os.path.abspath(html_path))
    tmp_name = os.path.splitext(os.path.basename(html_path))[0] + ".__fluid_audit__.html"
    tmp_path = os.path.join(folder, tmp_name)
    cleanup = []
    try:
        try:
            open(tmp_path, "wb").write(probe_html.encode("utf-8"))
            cleanup.append(tmp_path)
        except OSError:
            tmp_dir = tempfile.mkdtemp(prefix="fluid_audit_")
            tmp_path = os.path.join(tmp_dir, tmp_name)
            open(tmp_path, "wb").write(probe_html.encode("utf-8"))
            cleanup += [tmp_path, tmp_dir]
        url = "file:///" + tmp_path.replace("\\", "/")
        cmd = [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars",
               "--window-size=%d,%d" % (width, height), "--dump-dom", url]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=120)
        raw = res.stdout.decode("utf-8", "replace")
        idx = raw.rfind('<pre id="__stats">')
        if idx < 0:
            raise RuntimeError("无头浏览器未返回探针数据（可检查浏览器是否能启动，或页面 JS 是否报错）")
        end = raw.find("</pre>", idx)
        data = json.loads(html_mod.unescape(raw[idx + len('<pre id="__stats">'):end]))
        if keep:
            open(os.path.join(tempfile.gettempdir(), "fluid_audit_%d.json" % width), "w", encoding="utf-8").write(json.dumps(data))
        return data
    finally:
        for p in cleanup:
            try:
                if os.path.isdir(p):
                    os.rmdir(p)
                elif os.path.exists(p):
                    os.remove(p)
            except OSError:
                pass


def summarize(data, min_median=13.5, max_viz=66.0, floor=11.0):
    items = [it for it in data["items"] if it.get("t") not in ("text", "tspan")]
    chars = []
    for it in items:
        chars += [it["fs"]] * it["n"]
    chars.sort()
    n = len(chars) or 1
    vw, vh = data["vw"], data["vh"]
    # 中央主可视化：优先取最大的 SVG（控制台的行业主视图都是 SVG）；没有大 SVG 的页（如孔板矩阵用 HTML 网格）
    # 退而取「0.30–0.92 视口宽、>15% 视口高」的最宽内容块
    vecs = [v for v in data.get("vecs", []) if v["w"] > vw * 0.3]
    blocks = [b for b in data.get("blocks", []) if vw * 0.30 < b["w"] < vw * 0.92 and b["h"] > vh * 0.15]
    central = ("-", 0)
    if vecs:
        v = max(vecs, key=lambda v: v["w"])
        central = ("svg " + v["t"][:24], v["w"])
    elif blocks:
        b = max(blocks, key=lambda b: b["w"])
        central = (b["t"][:32], b["w"])
    return dict(
        vw=vw, vh=vh,
        median=pct(chars, 0.5), p25=pct(chars, 0.25), p90=pct(chars, 0.90),
        lt11=100.0 * sum(1 for c in chars if c < floor) / n,
        central_px=central[1], central_share=100.0 * central[1] / vw if vw else 0.0, central_name=central[0],
        page_overflow=(data["sw"] > vw + 1) or (data["sh"] > vh + 1),
        scroll="%dx%d" % (data["sw"], data["sh"]),
        clip=data.get("clip", []),
    )


def verdict(s, min_median, max_viz, max_lt11=20.0):
    reasons = []
    if s["page_overflow"]:
        reasons.append("页面溢出 scroll=%s vs viewport %dx%d" % (s["scroll"], s["vw"], s["vh"]))
    if s["vw"] >= 2400:
        if s["median"] < min_median:
            reasons.append("中位字号 %.1f < %.1f" % (s["median"], min_median))
        if s["lt11"] > max_lt11:
            reasons.append("小于 11px 占比 %.0f%% > %.0f%%" % (s["lt11"], max_lt11))
        if s["central_px"] and s["central_share"] > max_viz:
            reasons.append("中央主可视化占屏宽 %.0f%% > %.0f%%" % (s["central_share"], max_viz))
    else:
        if s["median"] < 9.5:
            reasons.append("中位字号 %.1f < 9.5" % s["median"])
    return reasons


def main(argv=None):
    ap = argparse.ArgumentParser(description="控制台流体适配量化验收（references/14-fluid-console.md）")
    ap.add_argument("html")
    ap.add_argument("--widths", default="1920,2560", help="逗号分隔的视口宽度，默认 1920,2560（高度按 9:16 自动取）")
    ap.add_argument("--min-median", type=float, default=13.5, help="宽屏（>=2400）中位字号下限，默认 13.5")
    ap.add_argument("--max-viz", type=float, default=66.0, help="宽屏中央主可视化占屏宽上限 %%，默认 66")
    ap.add_argument("--max-lt11", type=float, default=20.0, help="宽屏小于 11px 文字占比上限 %%，默认 20（rhodes 基准 17%%；家族页应为 0%%）")
    ap.add_argument("--json", default="", help="把汇总结果写入 JSON")
    ap.add_argument("--keep", action="store_true", help="保留每挡原始测量 JSON 到系统临时目录")
    a = ap.parse_args(argv)

    browser = find_browser()
    if not browser:
        print("找不到 Edge / Chrome：可用环境变量 FLUID_AUDIT_BROWSER 指定浏览器可执行文件。")
        return 2
    widths = [int(w) for w in a.widths.replace("，", ",").split(",") if w.strip()]
    print("audit: %s" % os.path.abspath(a.html))
    print("browser: %s" % browser)
    rows, failed = [], False
    for w in widths:
        h = int(round(w * 9 / 16.0))
        try:
            data = audit_one(browser, a.html, w, h, keep=a.keep)
        except Exception as e:  # noqa
            print("  [%d] 测量失败：%s" % (w, e))
            return 2
        s = summarize(data, a.min_median, a.max_viz)
        reasons = verdict(s, a.min_median, a.max_viz, a.max_lt11)
        s["reasons"] = reasons
        s["pass"] = not reasons
        rows.append(s)
        if reasons:
            failed = True
    print("")
    print("%-9s %-10s %7s %7s %7s %8s %10s  %s" % ("viewport", "scroll", "median", "p90", "lt11", "central", "central?", "verdict"))
    for s in rows:
        print("%-9s %-10s %6.1f  %6.1f  %6.0f%% %8s %9.0f%%  %s" % (
            "%dx%d" % (s["vw"], s["vh"]), s["scroll"], s["median"], s["p90"], s["lt11"],
            s["central_px"], s["central_share"], "PASS" if s["pass"] else "FAIL: " + "; ".join(s["reasons"])))
    print("")
    for s in rows:
        print("  [%dx%d] central block: %s (%dpx, %.0f%% vw) | hidden-clipped boxes: %d%s" % (
            s["vw"], s["vh"], s["central_name"], s["central_px"], s["central_share"], len(s["clip"]),
            (" -> " + "; ".join(s["clip"][:6])) if s["clip"] else ""))
    big, small = rows[-1], rows[0]
    if len(rows) >= 2 and big["vw"] >= 2400 and small["vw"] <= 2000:
        ratio = big["median"] / small["median"] if small["median"] else 0
        ok = ratio >= 1.2
        print("  scale check: median %.1f (@%d) -> %.1f (@%d) = x%.2f  %s" % (
            small["median"], small["vw"], big["median"], big["vw"], ratio, "PASS" if ok else "FAIL: 宽屏字号没有随视口放大（< x1.2）"))
        if not ok:
            failed = True
    if a.json:
        open(a.json, "w", encoding="utf-8").write(json.dumps(rows, ensure_ascii=False, indent=2))
    print("")
    print("RESULT: " + ("FAIL" if failed else "PASS"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
