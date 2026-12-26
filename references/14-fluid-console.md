# 14 · 控制台流体适配（1K / 2K / 4K 统一缩放）

> 适用：页面类型 = **控制台**（`admin-console` 后端管理后台 / `dashboard-hud` 仪表盘·HUD·监控大屏），尤其是「一套骨架 × 多阵营」的控制台家族。
> 来源：10 个阵营控制台成品页（`examples/04-控制台/`）的宽屏适配复盘——`rhodes-island.html` 一开始就用 `clamp()` 流体做对，其余 9 页写的是固定 px，在 2560 宽下出现「**文字太小、中间太大**」。本文把这套做法固化为规范 + 两个可执行脚本。

## 0. 先量，别看感觉：三个指标

| 指标 | 量法 | 合格线（2560×1440） |
|---|---|---|
| 中位字号（按字符数加权，排除 SVG 内 `<text>`） | `scripts/fluid_audit.py` | ≥ 13.5px（rhodes 14.7，家族实测 14.5） |
| 小于 11px 的文字占比 | 同上 | ≤ 20%（rhodes 17%，它保留了固定 10px 的微标签 token）；家族页目标 0%，可用 `--max-lt11 5` 卡严 |
| 中央主可视化占屏宽（最大 SVG / 主栏宽 ÷ 视口宽） | 同上 | ≤ 66%（rhodes 55%，家族 59–63%） |

量法：`python scripts/fluid_audit.py <html> --widths 1920,1440,2560,3840`——脚本把探针注入**临时副本**（源文件不改），用无头 Edge / Chrome 在每档 `--window-size` 下 `--dump-dom`，解析「每个文字元素的计算字号 + 宽高 + 溢出标记 + 最大 SVG / 主区块尺寸」，输出表格与 PASS / FAIL。没有脚本时也可手工：`getComputedStyle(el).fontSize` 统计 + `svg.getBoundingClientRect().width / innerWidth`。

## 1. 三根因（症状 → 根因）

| 症状（宽屏） | 根因 |
|---|---|
| 标题、列表、日志全是 10–11px，和 1920 时一模一样 | 字号 / 间距 / 控件高度全写固定 px，视口变宽它不动 |
| 中央越宽越霸屏（2560 时 67–73%，rhodes 只有 55%） | 三栏 `grid-template-columns: clamp(A,Bvw,C) minmax(0,1fr) clamp(D,Evw,F)` 的**上限在 1700–2200px 就到达**：侧栏停止变宽，`1fr` 独吞全部增量 |
| 平面图 / 剖面图里的标注（≈19px）反而比旁边正文（10px）大 | SVG `width:100%` + `viewBox` 等比放大：标签、线宽、节点一起放大，而 HTML 正文不放大 → 比例失衡 |
| 只放大文字后个别面板挤、顶栏塞不下 | 用 `vh` 或已封顶的自定义属性（`--xx-top-h`）锁死的高度没跟着长（见第 5 节） |

## 2. 基准公式（唯一公式）

```text
N px  →  clamp( N px , N ÷ 19.2 vw , N × 1.75 px )
```

- **1920 宽 = 基准**：与原设计逐像素一致（`19.2 = 1920 / 100`）；设计基准不是 1920 就把 19.2 换成 `基准宽/100`。
- 2560 宽 = ×1.333；3360 宽 ≈ ×1.75 **封顶**；3840 / 4K 不再继续长（与 rhodes 的 1K/2K/4K 封顶一致）。

| 原值 | 流体写法 | @1920 | @2560 | @3840 |
|---|---|---|---|---|
| 9px / 10px / 10.5px（微字） | `clamp(11px, .5729vw, 19.25px)`（11px 下限） | 11 | 14.5 | 19.25 |
| 11px | `clamp(11px, .5729vw, 19.25px)` | 11 | 14.5 | 19.25 |
| 12px | `clamp(12px, .625vw, 21px)` | 12 | 15.8 | 21 |
| 13px | `clamp(13px, .6771vw, 22.75px)` | 13 | 17.2 | 22.75 |
| 14px | `clamp(14px, .7292vw, 24.5px)` | 14 | 18.5 | 24.5 |
| 28px（页标题） | `clamp(28px, 1.4583vw, 49px)` | 28 | 37.0 | 49 |
| 40px（大读数） | `clamp(40px, 2.0833vw, 70px)` | 40 | 52.8 | 70 |

## 3. 哪些属性参加、哪些不参加

**参加**（脚本白名单）：`font-size`、`line-height`（px 值）、`gap` / `row-gap` / `column-gap`、`padding*`、`margin*`、`height` / `min-height` / `max-height`、`width` / `min-width` / `max-width`、`top` / `right` / `bottom` / `left` / `inset`、`flex` / `flex-basis`、`grid-template-columns` / `grid-template-rows` / `grid-auto-rows`、**纯 px 的自定义属性**（如 `--yn-cut: 12px`）。

**不参加**：`border*`（1px 发丝线、2–3px 装饰条保持像素清晰）、`border-radius`、`box-shadow`、`text-shadow`、`transform`、`transform-origin`、`clip-path`、`background*`、`outline`、`opacity`、`transition` / `animation`、`stroke*` / `fill`、`letter-spacing`（用 em 自动跟随字号）、`font-family` / `font-weight`。

**规则级跳过**：

1. **加载层 `.boot*`**——它本来就是全屏大字号 + 自带 `clamp()`，再套一层会双重放大。
2. **`@media` 块内已有的 `clamp()`**——那是窄屏专用改值，重定基会破坏小屏布局。
3. **SVG 内部规则**（选择器含 `svg`，或声明里有 `fill:` / `stroke`）——它们随 `viewBox` 等比缩放，**绝对不要**再乘 vw。

**已有 `clamp(Apx, Bvw, Cpx)` 的处理**：在 1920 之前就已封顶的（绝大多数面板标题 / 读数都是），按 1920 时的有效值 `eff = clamp(A, B×19.2, C)` 重新定基为 `clamp(effpx, eff÷19.2 vw, eff×1.75px)`。例：rhine-lab `.panel-title h2: clamp(13px,1.02vw,16px)`（1771px 就封顶 16px）→ `clamp(16px,.8333vw,28px)`。单位是 `vh` / `%` 的 clamp（如 `clamp(96px,9.4vh,128px)`）不动。

## 4. 布局规则（治「中间太大」）

1. **三栏列宽只抬上限**：`grid-template-columns: clamp(A,Bvw,C) minmax(0,1fr) clamp(D,Evw,F)` → `clamp(A,Bvw,2C) minmax(0,1fr) clamp(D,Evw,2F)`。下限 A/D 与 vw 斜率 B/E **原样保留**。
   - 为什么：≤1920 行为与设计稿一致（小屏不回归）；1920 以上侧栏按原 vw 比例继续长，中央回到 59–63%（rhodes 55–58% 是它自己的 2.15:1 设计比例，不要求对齐）。
   - 反例：把下限直接抬成原上限（`clamp(276px,14.375vw,483px)`）→ 1440 笔记本上左栏占比从 15.5% 变 19%，中央被挤。
2. **中央主可视化只让容器随栏宽走**：SVG 的 `viewBox` 由 JS 按 `stage.clientWidth / clientHeight` 计算，内部 `text`、线宽、节点全用用户单位——**不写 vw clamp**，让它只吃「容器变大」这一份放大。
3. **微字 11px 下限**：`font-size` 小于 11px 的值（9 / 10 / 10.5px）统一以 11px 为基准再走公式（1920 下即抬高 1–2px，可读性对齐 rhodes 的 10px 微标签 + 大标题跨度）。页脚、证据标注同样适用。
4. **整页一屏**：外壳 `height:100vh / 100dvh` 保持不变；壳内用 `calc(100vh - 顶栏px)` 的地方，只要减数与顶栏高度是同一个 N，转换后两边相等自动对齐（不要只改一边）。

## 5. 单页特例（脚本跑完必须人工看的两类）

| 症状 | 实例 | 处理 |
|---|---|---|
| 面板高度用 `vh` 写死，字放大后可见行数变少、日志区显挤 | ursus `.log-panel{height:clamp(164px,22vh,200px)}` | 改成随宽度流体：`height:clamp(200px,10.4167vw,350px)`（1920 仍 200px，2560 → 264px） |
| 顶栏 / 外壳高度是自定义属性且早已封顶 | rhine-lab `--rl-top-h:clamp(50px,3.5vw,62px)`（2560 下还是 62px，而顶栏字已 24px） | 重定基 `clamp(62px,3.2292vw,108.5px)`；`calc(100vh - var(--rl-top-h))` 随之同步 |
| 抽屉宽度 `min(540px,100vw)` | 各页 `.drawer` | 脚本已写成 `min(clamp(540px,28.125vw,945px),100vw)`，窄屏 `min()` 仍取 540 |
| 读数值 / KPI 大数字已被 clamp 封顶 | `.ro-num b: clamp(32px,2.9vw,44px)` | 重定基后 `clamp(44px,2.2917vw,77px)`：2560 下 58px（改前被封在 44px） |

## 6. 禁止

- **不要用整页 `zoom` / `transform: scale()` / 全局改 `rem` 基准来「一拉了之」**：`position:fixed` 浮层、`100vh`、指针坐标、canvas 都会错位，小屏还会一起变形。
- **不要把「参考 rhodes」理解成抄 rhodes 的界面**：改的只是尺寸随视口的行为；每页的主可视化、配色、字体气质、切角方向、读数带样式、加载动画一律保留本阵营自己的（见 `11-templates.md`「控制台类型总纲」）。
- 不要动 HTML 结构与 JS（只允许第 5 节这类单页 CSS 值修正）；不要给 SVG 内 `text` 加 vw clamp；不要用 `overflow:hidden` 去「修」被撑破的容器。

## 7. 改完验收（主挡 + 回归挡）

| 视口 | 检查 | 合格 |
|---|---|---|
| 2560×1440 | 中位字号 / p90 / <11px 占比 | ≥13.5px / ≥16px / ≤20%（参考：rhodes 14.7 / 18.8 / 17%；家族 14.5 / 15.8–18.5 / 0%） |
| 2560×1440 | 中央主可视化占屏宽 | ≤66%（rhodes 55%，家族 59–63%） |
| 2560×1440 | 页面滚动 | `scrollWidth ≤ innerWidth` 且 `scrollHeight ≤ innerHeight` |
| 1920×1080 | 与原设计一致 | 字号、区块尺寸同改前（仅微字 9/10→11px）；无新增溢出 |
| 1440×900 / 1280×800 | 不回归 | 侧栏占比、字号与改前基本一致（只有微字下限 11px 的差异） |
| 3840×2160 | 封顶 | 字号 ≈1.75×（≈19px），不出现 2–3 倍巨型字 |
| 任意 | 裁切 | 新增 `overflow:hidden` 裁切 = 0；只允许原本设计的 `overflow:auto` 滚动列表超出 |
| 任意 | JS / 结构 | 除 `<style>` 外字节一致；控制台无报错；切区 / 选中 / 抽屉 / 筛选 / 重播加载 / 氛围开关照旧 |

**实测（10 阵营控制台，改前 → 改后 @2560×1440）**

| 页面 | 中位字号 | <11px 文字占比 | 中央主可视化占屏宽 |
|---|---|---|---|
| rhodes-island（基准实现，未改） | **14.7**（@1920 为 11） | **17%**（固定 10px 微标签 token） | **55%** |
| aegir | 11 → 14.5 | 42% → 0% | 73% → 63% |
| iberia | 11 → 14.5 | 41% → 0% | 73% → 63% |
| kjerag | 10 → 14.5 | 59% → 0% | 73% → 63% |
| laterano | 10 → 14.5 | 61% → 0% | 71% → 60% |
| leithanien | 11 → 14.5 | 31% → 0% | 67% → 59% |
| rhine-lab | 11 → 14.5 | 34% → 0% | 71% → 63% |
| ursus | 10 → 14.5 | 66% → 0% | 69% → 61% |
| victoria | 11 → 14.5 | 32% → 0% | 69% → 61% |
| yan | 10 → 14.5 | 74% → 0% | 69% → 60% |

> 说明：rhodes 的 <11px 占比 17% 来自它固定 10px 的微标签 token；家族页把微字下限设成 11px，所以是 0%。两者中位字号持平即视为「同一可读档位」。

## 8. 操作步骤（脚本）

```bash
# 1) 先生成到新文件（不覆盖原件；保留 LF，只改 <style> 内声明）
python scripts/fluidify_console.py in.html out.html
#    可选参数：--cap 1.75（封顶倍数） --base 1920（基准宽） --floor 11（微字下限）

# 2) 人工看第 5 节两类特例（vh 定高面板、早已封顶的容器变量 / 顶栏高度）

# 3) 量化验收（自动探测 Edge / Chrome；探针注入临时副本，源文件不改）
python scripts/fluid_audit.py out.html --widths 1920,1440,2560,3840
#    输出每档：中位 / p90 字号、<11px 占比、最大 SVG / 主区块占屏宽、页面是否溢出、被裁切容器清单，以及 PASS / FAIL

# 4) 两挡截图核对（无头浏览器；?skipintro 或等待 boot 结束再截主界面）
msedge --headless=new --disable-gpu --hide-scrollbars --window-size=2560,1440 --screenshot=out-2560.png file:///.../out.html
msedge --headless=new --disable-gpu --hide-scrollbars --window-size=1920,1080 --screenshot=out-1920.png file:///.../out.html

# 5) 风格 lint + 交互回归，确认后替换正式文件（先备份原件到工作区 backup/）
python scripts/style_lint.py out.html
```

`fluidify_console.py` 做了什么：① 只处理 `<style>` 内的声明（`prop: value;` / `}` 结尾）；② 规则级跳过 `.boot*`、SVG 内部（`fill:` / `stroke` / 选择器含 `svg`）、`@media` 内已有 clamp；③ 白名单属性里的每个 `Npx`（N ≥ 4）→ `clamp(Npx, N÷19.2vw, N×1.75px)`；④ 已有 `clamp(Apx,Bvw,Cpx)` 按 1920 有效值重定基（`grid-template-columns / rows` 走「下限与 vw 不变、上限 ×2」）；⑤ `font-size` 套 11px 下限；⑥ 其余字节（HTML / JS / 注释内符号）不动，输出 LF 换行。

## 9. 与模板 / 家族的关系

- 模板 `assets/templates/rhodes-warehouse-console.html` 是这套流体的基准实现（157 处 `clamp()`）：左栏 `clamp(170px,14vw,560px)`、中 : 右 = `2.15 : 1`、`--prts-cut: clamp(9px,.62vw,20px)`。
- 其它阵营控制台（见 `11-templates.md`「控制台类型总纲」）**只继承尺寸行为**：`data-ak-faction` 皮肤、主可视化、切角、读数带、加载动画都是各自实现的——同一家族不能只换配色与文案（错题本 M28），也不能把 rhodes 的骨架整页搬过去。
- 新做控制台页时：先按 `11-templates.md` 选骨架与主可视化 → 写 CSS 时直接就用 `clamp()` 流体（不用事后脚本）→ 交付前跑 `fluid_audit.py` 两挡验收。
