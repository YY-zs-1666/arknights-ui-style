# Arknights UI Style

**[中文](#中文) ｜ [English](#english)**

> 把任意界面做成《明日方舟》阵营视觉风格的 AI Skill ｜ An Arknights-inspired faction UI generation Skill
> 非官方、非商业的风格研究项目；不复制游戏官方贴图、立绘、Logo、字体，产出界面全部为原创重画。

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Format](https://img.shields.io/badge/format-SKILL.md-111111)
![Factions](https://img.shields.io/badge/factions-23-e27414)
![Templates](https://img.shields.io/badge/templates-8-cc3344)
![Backgrounds](https://img.shields.io/badge/backgrounds-58-22c8e6)
![Examples](https://img.shields.io/badge/examples-50-4eac72)
![Game assets](https://img.shields.io/badge/game%20assets-none-black)
![Built with Trae](https://img.shields.io/badge/built%20with-Trae-2f6fed)

---

## 中文

### 这是什么

给 AI Agent 用的 UI 设计 / 开发 Skill：按**行业**路由到《明日方舟》阵营皮肤，用 token 驱动的 CSS 输出**灰阶工业底 + 医疗青蓝功能色 + 直角几何 + 中英双层排版 + 高信息密度**的完整可运行界面（官网首页、档案详情页、产品落地页、控制台 / 数据看板、画廊展演等）。

Skill 内含：主规范 `SKILL.md`、18 篇细则文档（`references/00–17`）、三层 token 与 23 个阵营皮肤、`.ak-*` 组件库、48 枚线性图标、动效套件、8 个成品模板页、50 页示例页、58 张背景图素材库，以及 3 个可执行的校验脚本。

> 本 Skill 使用 [Trae](https://www.trae.ai/) 制作（AI 辅助设计与开发）。
>
> 视觉规范与配色依据：对《明日方舟》各阵营「特别映像」PV 与实机 UI 抽帧取色，并结合 23 篇阵营美术设计语言分析整理而成。

### 特性

- **行业 → 阵营路由**：医疗/生物科技 → 莱茵生命，仓储物流/后台终端 → 罗德岛，快递/电商 → 企鹅物流，科技/金融 → 哥伦比亚，安保/军工 → 黑钢国际，重工/制造 → 维多利亚……共 23 个阵营，附行业画像、术语表与证据标注规范。
- **先确认后动工**：第 0 步行业路由 → 固定 9 项激活提问（页面类型 / 风格强度 / 核心内容 / 视口 / 主操作 / 品牌禁区 / 状态与数据 / 交付物 / 背景图）+ 每次根据客户背景动态生成的至少 10 个追问（不计入固定 9 项）→「设计约定确认表」→ 用户确认后才开始制作。
- **阵营美术路线**：依据《明日方舟》各阵营「特别映像」PV 抽帧与实机 UI 实测配色定义皮肤 token（底色、纸色、墨色、强调色、展示字体），配合 80/12/5 配色、直角几何、中英双层排版与高信息密度；23 篇阵营美术设计语言全文档案随仓库提供（`references/15-faction-art-notes.md`）。
- **完整设计资产**：三层 token（`assets/tokens.css`）+ 23 阵营皮肤（`assets/factions.css`）+ `.ak-*` 组件库 + 48 枚 SVG 图标 + `window.AKMotion` 动效套件。
- **8 个成品模板**：控制台 / 叙事官网 / 博物馆 / 档案馆 / 产品落地页 / 企业档案，单文件可运行，含原创示意图。
- **背景图三选一**：使用已有素材库（默认，默认画面必有背景图）/ 生成新图 / 不要背景图，内置 10 个阵营 58 张 16:9 原创 AI 场景图。
- **两遍校验闭环**：风格 lint + 控制台流体适配转换与无头浏览器验收 + 错题本复检。

### 效果预览

#### 成品模板（`assets/templates/`）

| | |
|---|---|
| ![罗德岛仓储控制台](docs/screenshots/tpl-01-rhodes-warehouse-console.webp)<br>**罗德岛 · 仓储控制台** `rhodes-warehouse-console`<br>PRTS 橙绿终端、等距 3D 库位、拖动旋转 / 滚轮缩放 / 立体平面切换 | ![莱茵生命官网首页](docs/screenshots/tpl-02-rhine-lab-narrative.webp)<br>**莱茵生命 · 官网首页** `rhine-lab-narrative`<br>浅色 ANALYSIS OS、滚动驱动叙事 |
| ![大炎历史博物馆](docs/screenshots/tpl-03-yan-history-museum.webp)<br>**大炎 · 历史博物馆** `yan-history-museum`<br>旧纸底 + 墨黑 + 赭红、衬线标题、馆藏数据 | ![伊比利亚海事档案馆](docs/screenshots/tpl-04-iberia-maritime-archive.webp)<br>**伊比利亚 · 海事档案馆** `iberia-maritime-archive-home`<br>羊皮纸白 + 石板蓝 + 黄铜、海图与灯塔 |
| ![龙门岁垣落地页](docs/screenshots/tpl-05-lungmen-citywall-landing.webp)<br>**龙门 · 岁垣 SY-07 落地页** `lungmen-citywall-landing`<br>产品落地页骨架：参数条 + 结构层次 + 规格 | ![谢拉格霜脊落地页](docs/screenshots/tpl-06-snowline-kj04-landing.webp)<br>**谢拉格 · 霜脊 KJ-04 落地页** `snowline-kj04-landing`<br>极地遥测站产品页、雪白 + 板岩蓝 + 暖铜 |
| ![乌萨斯钢铁纪年档案](docs/screenshots/tpl-07-ursus-steel-chronicle.webp)<br>**乌萨斯 · 北境钢铁纪年** `ursus-steel-chronicle-archive`<br>浅色档案阅读页、sticky 目录、时间轴 | ![维多利亚重工企业档案](docs/screenshots/tpl-08-victoria-heavy-works.webp)<br>**维多利亚 · 重工企业档案** `victoria-heavy-works-archive`<br>深色档案页、黄铜徽记、重工数据 |

#### 同一套规范 · 5 种页面类型 × 10 个阵营

用本 skill 生成的 50 页示例，**源文件已随仓库提供在 [`examples/`](examples/)**——打开 [`examples/index.html`](examples/index.html) 可浏览「类型 × 阵营」矩阵索引，每个单页均可直接双击打开（背景图直接引用仓库 `assets/bg/<阵营>/` 下的 webp）。其中 10 个阵营控制台均做了 1K / 2K / 4K 流体适配：字号 / 间距 / 控件随视口按 `clamp(N, N÷19.2vw, N×1.75)` 放大，2560 宽下中位字号 11 → 14.5px、中央主可视化占屏 67–73% → 59–63%，全部通过 `scripts/fluid_audit.py`（规范见 `references/14-fluid-console.md`）：

| | |
|---|---|
| ![大炎官网首页](docs/screenshots/page-01-home-yan.webp)<br>**01 官网首页 · 大炎** 文渊博物院 | ![拉特兰档案详情页](docs/screenshots/page-02-archive-laterano.webp)<br>**02 档案详情页 · 拉特兰** 公证档案 `LR-2026-0847` |
| ![谢拉格产品落地页](docs/screenshots/page-03-landing-kjerag.webp)<br>**03 产品落地页 · 谢拉格** 霜脊 KJ-04 极地遥测站 | ![罗德岛控制台](docs/screenshots/page-04-console-rhodes.webp)<br>**04 控制台 · 罗德岛** 仓储总览 `WAREHOUSE 07` |
| ![阿戈尔画廊展演](docs/screenshots/page-05-gallery-aegir.webp)<br>**05 画廊展演 · 阿戈尔** 深海影像与展陈图版 | ![50 页矩阵索引](docs/screenshots/page-06-matrix-index.webp)<br>**矩阵索引** 类型 × 阵营 50 页入口 |

#### 背景图素材库（`assets/bg/`，10 个阵营 58 张）

![背景图素材库总览](docs/screenshots/bg-library.webp)

> 16:9 原创 AI 场景图（webp，约 5.1MB），命名 `<key>-NN-<slug>.webp`，均无文字与水印；第 9 项选 B 时按页面类型挑图，选 C 时生成的新图会存回同目录复用。

### 仓库结构

```text
arknights-ui-style/
├─ SKILL.md                  主规范：第 0 步行业路由 → 固定 9 项 + 客户背景 ≥10 问 → 确认表 → 工作流 9 步
├─ references/               细则文档（00–17，共 18 篇）
│  ├─ 00-industry-routing.md     行业 → 阵营路由、23 阵营画像、术语表、证据标注
│  ├─ 01-tokens.md               实测配色与三层 token
│  ├─ 02-components.md           组件规格与状态矩阵
│  ├─ 03-layout.md               页面类型与布局
│  ├─ 04-iconography.md          图标规范（SVG 重画）
│  ├─ 05-typography-voice.md     中英双层排版与文案语气
│  ├─ 06-motion.md               动效与加载动画规范
│  ├─ 07-do-dont.md / 08-quality-checklist.md / 09-slop-audit.md
│  ├─ 10-intake-questions.md     固定 9 项 + 客户背景 ≥10 问与确认表
│  ├─ 11-templates.md            行业模板登记表与复现配方（含「控制台类型总纲」）
│  ├─ 12-mistake-log.md          错题本（30 条规则 + 60 秒速查）
│  ├─ 13-background-images.md    背景图规范（三选一）
│  ├─ 14-fluid-console.md        控制台流体适配（1K / 2K / 4K 统一缩放、两挡验收）
│  ├─ 15-faction-art-notes.md    23 个阵营美术设计语言档案（全文，约 180 KB）
│  ├─ 16-cross-industry-ui-notes.md  跨行业 UI 模式与动效参考（外部案例清洗版）
│  └─ 17-mobile-app-layouts.md  移动 App 组件与布局 · 移动端视觉层（33 张参考图结构 + 6 种底栏变体）
├─ assets/
│  ├─ tokens.css / factions.css      三层 token 与 23 个阵营皮肤
│  ├─ motion.css / motion.js         可复用动效套件（window.AKMotion）
│  ├─ components/                    组件库 CSS（.ak-* + 移动端视觉层）、总览页与 33 屏移动组件画廊
│  ├─ icons/                         48 枚 24×24 线性图标（SVG + sprite + 预览页）
│  ├─ templates/                     8 个行业模板（含原创示意图）
│  └─ bg/                            背景图素材库（按阵营中文名分目录，58 张 webp）
├─ scripts/
│  ├─ style_lint.py           风格校验（圆角 / 配色 / 字体 / emoji）
│  ├─ fluidify_console.py     控制台流体转换器（固定 px → clamp 流体，只改 CSS）
│  ├─ fluid_audit.py          控制台流体验收（无头浏览器多挡量测，PASS·FAIL）
│  ├─ extract_palette.py      从截图提取主色 / 强调色
│  └─ build_icons.py          生成图标集与 sprite
├─ eval/rubric.md             评分表
├─ examples/                  50 页示例（5 种页面类型 × 10 个阵营）+ 矩阵索引 index.html
│  └─ 01-官网首页/ … 05-画廊展演/   每类 10 个阵营各 1 页（单文件 HTML；背景与示意图直接引用仓库 assets/）
└─ docs/screenshots/          效果预览图（README 配图）
```

### 安装

把整个目录放进 Agent 的 skills 目录即可（任何支持 `SKILL.md` 规范的客户端均可，如 TRAE、Claude Code）：

> `~/.trae-cn/skills/` 为 TRAE 中国版的用户技能目录；其他客户端请放到对应的 skills 目录。

```bash
# TRAE
git clone https://github.com/YY-zs-1666/arknights-ui-style.git ~/.trae-cn/skills/arknights-ui-style

# Claude Code
git clone https://github.com/YY-zs-1666/arknights-ui-style.git ~/.claude/skills/arknights-ui-style
```

### 使用流程

1. **第 0 步 · 行业路由**：说明界面用在什么行业 → 自动路由到阵营（医疗 → 莱茵生命，仓储物流 → 罗德岛，重工 → 维多利亚……）
2. **固定 9 项激活提问 + 客户背景 ≥10 问**（见 `references/10-intake-questions.md`）：先问固定 9 项（页面类型 → 风格（强度 A/B/C + 阵营 + 明暗）→ 核心内容 → 视口 → 主操作 → 品牌禁区 → 状态与数据 → 交付物 → 背景图），并每次根据客户背景动态追问至少 10 个问题（不计入固定 9 项，即使要求默认也必须问）
3. **设计约定确认表**：整理全部选择发给用户，确认后才开始制作
4. **制作 → 第一遍校验**：`style_lint.py` 0 issue + 质量清单 + 背景图检查（控制台另跑 `fluid_audit.py`）
5. **第二遍复检**：对照 `references/12-mistake-log.md` 逐条核对并重跑第一遍检测
6. **交付**：设计约定、背景图来源、token / 组件 / 状态、检测结论

### 背景图（第 9 项三选一）

| 选项 | 行为 |
|---|---|
| **A 不要背景图**（仅明确选择时） | 纯色 / 纸感 / 几何纹理；页面不得出现任何图片背景 |
| **B 使用已有背景图**（默认） | 从素材库 `assets/bg/<阵营中文名>/` 按阵营与页面主题选图（可指定文件，或按页面主题推荐；素材库无合适图时按 C 生成）；也可指定你自己的素材库目录 |
| **C 生成新背景图** | 按阵营与页面主题生成（行业场景 + 阵营主色 + 留白 + 无文字/水印/UI/人物，16:9），保存回 `assets/bg/<阵营中文名>/<key>-NN-<slug>.webp`，下次可复用 |

素材库现状：10 个阵营共 58 张 16:9 webp（约 5.1MB）——阿戈尔 / 拉特兰 / 莱塔尼亚 / 维多利亚 / 乌萨斯 / 谢拉格 / 伊比利亚 / 罗德岛各 5 张，大炎 7 张，莱茵生命 11 张；命名 `<key>-NN-<slug>.webp`（如 `aegir-01-deepsea-station.webp`、`rhodes-02-logistics-bay.webp`），均无文字与水印。

页面内规则（详见 `references/13-background-images.md`）：复制到输出 HTML 同目录或 `assets/` 后用相对路径引用；叠遮罩保证正文对比度 ≥ 4.5:1；背景层 `z-index:0`、`pointer-events:none`、`aria-hidden`；不遮加载动画 / 弹窗 / 导航；窄屏隐藏或减弱；不用绝对路径、外链、base64 内联。

### 校验

环境：Python 3.9+；控制台验收需本机安装 Edge 或 Chrome（无头模式）。

```bash
# 1) 风格 lint：期望 checked N file(s), 0 issue(s)
python scripts/style_lint.py <html-or-css-file-or-dir>

# 2) 控制台旧页一次性转流体（只改 <style>，输出新文件）
python scripts/fluidify_console.py in.html out.html

# 3) 控制台流体验收：期望 RESULT: PASS
python scripts/fluid_audit.py out.html --widths 1920,1440,2560,3840
```

检查项：`border-radius` 只允许 `0 / 50% / var(--ak-radius-pill)`；hex 必须来自 `tokens.css` / `factions.css`；字体需用 `var(--ak-font-*)` 或批准栈；可见文本无 emoji。质量评分见 `eval/rubric.md`。

### 版权与素材说明

- 作者：[@YY-zs-1666](https://github.com/YY-zs-1666) · 项目地址：https://github.com/YY-zs-1666/arknights-ui-style
- 本仓库**不包含**《明日方舟》游戏官方素材（立绘、截图、图标、贴图、字体、音频），所有图标、插画与界面均为原创重画。
- `assets/bg/` 背景图、`assets/templates/` 内的产品示意图均为 AI 原创场景 / 插画，不含游戏角色、Logo 与水印。
- 模板不引用任何外部图片、字体或音频；音乐为内置 WebAudio 环境音合成，本地自行放置的音频文件（`*.mp3` 等）已被 `.gitignore` 排除。
- 《明日方舟》及相关名称、角色、视觉元素的版权归鹰角网络（Hypergryph）所有；本项目与鹰角网络无关，产出为原创风格化界面，仅供学习与研究。
- 本仓库代码与文档采用 MIT License，见 `LICENSE`。

---

## English

### What is this

An AI-agent UI design & development skill that recreates the **Arknights** faction visual language in runnable HTML/CSS. It routes by **industry** to a faction skin and generates interfaces driven by design tokens: **industrial grayscale base + medical cyan-blue accent + square geometry + bilingual (CN/EN) typography + high information density**. Page types cover homepages, archive/detail pages, product landing pages, consoles/dashboards and galleries.

The skill ships a main spec (`SKILL.md`), 18 reference documents (`references/00–17`), three-layer tokens with 23 faction skins, an `.ak-*` component library, 48 line icons, a motion kit, 8 production-ready templates, 50 demo pages, a 58-image background library, and 3 runnable audit scripts.

> Built with [Trae](https://www.trae.ai/) (AI-assisted design and development).
>
> Visual basis: color sampling from Arknights faction "Special Video" (特别映像) PV frames and in-game UI screenshots, combined with 23 faction art-direction essays.

### Highlights

- **Industry → faction routing**: healthcare/biotech → Rhine Lab, logistics/back-office → Rhodes Island, delivery/e-commerce → Penguin Logistics, tech/finance → Columbia, security/defense → Blacksteel, heavy industry → Victoria, and more — 23 factions with industry profiles, glossaries and evidence labels.
- **Confirm before building**: Step 0 industry routing → 9 fixed intake questions (page type / style strength / core content / viewport / primary action / brand constraints / states & data / deliverables / background) + at least 10 tailored client-background questions asked every time (not counted in the fixed 9) → a "design agreement confirmation table" → build only after the user confirms.
- **Faction art direction**: 23 faction skins derived from color sampling of Arknights "Special Video" (特别映像) PV frames and in-game UI screenshots (base, paper, ink, accent, display type), paired with an 80/12/5 color ratio, square geometry, bilingual typography and high information density; a full-text archive of 23 faction art-direction essays ships in `references/15-faction-art-notes.md`.
- **Complete design assets**: three-layer tokens (`assets/tokens.css`) + 23 faction skins (`assets/factions.css`) + `.ak-*` component library + 48 SVG icons + `window.AKMotion` motion kit.
- **8 finished templates**: console / narrative homepage / museum / archive / product landing page / corporate dossier — all single-file runnable with original illustrations.
- **Backgrounds, three options**: pick from the built-in library (default) / generate a new one / none (only if explicitly chosen). The library contains 58 original 16:9 AI scene images across 10 factions.
- **Two-pass verification loop**: style lint + fluid console conversion & headless-browser audit + mistake log re-check.

### Preview

#### Finished templates (`assets/templates/`)

| | |
|---|---|
| ![Rhodes Island warehouse console](docs/screenshots/tpl-01-rhodes-warehouse-console.webp)<br>**Rhodes Island · Warehouse Console** `rhodes-warehouse-console`<br>PRTS amber/green terminal, isometric 3D storage grid, drag-rotate / wheel-zoom / 3D–2D toggle | ![Rhine Lab homepage](docs/screenshots/tpl-02-rhine-lab-narrative.webp)<br>**Rhine Lab · Homepage** `rhine-lab-narrative`<br>Light ANALYSIS OS theme, scroll-driven narrative |
| ![Yan History Museum](docs/screenshots/tpl-03-yan-history-museum.webp)<br>**Yan · History Museum** `yan-history-museum`<br>Aged paper + ink black + ochre red, serif headings, collection data | ![Iberia Maritime Archive](docs/screenshots/tpl-04-iberia-maritime-archive.webp)<br>**Iberia · Maritime Archive** `iberia-maritime-archive-home`<br>Parchment white + slate blue + brass, sea charts and lighthouse |
| ![Lungmen Citywall landing](docs/screenshots/tpl-05-lungmen-citywall-landing.webp)<br>**Lungmen · Suiyuan SY-07 Landing** `lungmen-citywall-landing`<br>Product landing skeleton: spec bar + structural layers + specs | ![Kjerag Snowline landing](docs/screenshots/tpl-06-snowline-kj04-landing.webp)<br>**Kjerag · Snowline KJ-04 Landing** `snowline-kj04-landing`<br>Polar telemetry station product page, snow white + slate blue + warm copper |
| ![Ursus Steel Chronicle](docs/screenshots/tpl-07-ursus-steel-chronicle.webp)<br>**Ursus · Northern Steel Chronicle** `ursus-steel-chronicle-archive`<br>Light archive reading page, sticky TOC, timeline | ![Victoria Heavy Works](docs/screenshots/tpl-08-victoria-heavy-works.webp)<br>**Victoria · Heavy Works Dossier** `victoria-heavy-works-archive`<br>Dark dossier page, brass emblem, heavy-industry data |

#### One spec · 5 page types × 10 factions

50 demo pages generated with this skill — **the source files are included in [`examples/`](examples/)**. Open [`examples/index.html`](examples/index.html) for the page-type × faction matrix; every page opens directly in a browser (backgrounds reference the webp files under the repo's `assets/bg/<faction>/`). All 10 faction consoles were fluidly adapted for 1K / 2K / 4K viewports: type, spacing and controls scale as `clamp(N, N÷19.2vw, N×1.75)`. At 2560px the median font size rises from 11 to 14.5px and the central primary visualization drops from 67–73% to 59–63% of screen width — all passing `scripts/fluid_audit.py` (see `references/14-fluid-console.md`):

| | |
|---|---|
| ![Yan homepage](docs/screenshots/page-01-home-yan.webp)<br>**01 Homepage · Yan** Wenyuan Museum | ![Laterano archive](docs/screenshots/page-02-archive-laterano.webp)<br>**02 Archive Detail · Laterano** Notarial record `LR-2026-0847` |
| ![Kjerag landing page](docs/screenshots/page-03-landing-kjerag.webp)<br>**03 Landing Page · Kjerag** Snowline KJ-04 Polar Telemetry Station | ![Rhodes Island console](docs/screenshots/page-04-console-rhodes.webp)<br>**04 Console · Rhodes Island** Warehouse overview `WAREHOUSE 07` |
| ![Aegir gallery](docs/screenshots/page-05-gallery-aegir.webp)<br>**05 Gallery · Aegir** Deep-sea imagery and exhibition plates | ![50-page matrix index](docs/screenshots/page-06-matrix-index.webp)<br>**Matrix Index** 50 entries by page type × faction |

#### Background library (`assets/bg/`, 10 factions, 58 images)

![Background library overview](docs/screenshots/bg-library.webp)

> Original 16:9 AI scene images (webp, ~5.1 MB), named `<key>-NN-<slug>.webp`, free of text and watermarks. Option B picks by page type; option C saves newly generated images back to the same folder for reuse.

### Repository layout

```text
arknights-ui-style/
├─ SKILL.md                  Main spec: Step 0 industry routing → 9 fixed + ≥10 client-background questions → confirmation table → 9-step workflow
├─ references/               18 reference docs (00–17)
│  ├─ 00-industry-routing.md     Industry → faction routing, 23 profiles, glossary, evidence labels
│  ├─ 01-tokens.md               Measured palettes and three-layer tokens
│  ├─ 02-components.md           Component specs and state matrix
│  ├─ 03-layout.md               Page types and layouts
│  ├─ 04-iconography.md          Icon guidelines (redrawn as SVG)
│  ├─ 05-typography-voice.md     Bilingual typography and copy tone
│  ├─ 06-motion.md               Motion and loading-animation guidelines
│  ├─ 07-do-dont.md / 08-quality-checklist.md / 09-slop-audit.md
│  ├─ 10-intake-questions.md     9 fixed questions + ≥10 client-background questions and confirmation table
│  ├─ 11-templates.md            Template registry and reproduction recipes (incl. console master spec)
│  ├─ 12-mistake-log.md          Mistake log (30 rules + 60-second pre-delivery check)
│  ├─ 13-background-images.md    Background rules (three options)
│  ├─ 14-fluid-console.md        Fluid console scaling for 1K / 2K / 4K and two-tier acceptance
│  ├─ 15-faction-art-notes.md    23 faction art-direction essays (full text, ~180 KB)
│  ├─ 16-cross-industry-ui-notes.md  Cross-industry UI patterns & motion notes (cleaned external digest)
│  └─ 17-mobile-app-layouts.md  Mobile app components & layouts · mobile visual layer (33 reference structures + 6 tab-bar variants)
├─ assets/
│  ├─ tokens.css / factions.css  Three-layer tokens and 23 faction skins
│  ├─ motion.css / motion.js     Reusable motion kit (window.AKMotion)
│  ├─ components/                Component CSS (.ak-* + mobile visual layer), showcase page and 33-screen mobile gallery
│  ├─ icons/                     48 24×24 line icons (SVG + sprite + preview)
│  ├─ templates/                 8 industry templates (with original illustrations)
│  └─ bg/                        Background library (per-faction folders, 58 webp files)
├─ scripts/
│  ├─ style_lint.py              Style lint (radius / palette / fonts / emoji)
│  ├─ fluidify_console.py        Console fluid converter (fixed px → clamp, CSS only)
│  ├─ fluid_audit.py             Console fluid audit (headless browser, PASS/FAIL)
│  ├─ extract_palette.py         Extract dominant / accent colors from screenshots
│  └─ build_icons.py             Build icon set and sprite
├─ eval/rubric.md                Scoring rubric
├─ examples/                     50 demo pages (5 page types × 10 factions) + matrix index.html
│  └─ 01-官网首页/ … 05-画廊展演/  10 faction pages per type (single-file HTML; backgrounds and illustrations reference repo assets/ directly)
└─ docs/screenshots/             Preview images used in this README
```

### Installation

Drop the whole folder into your agent's skills directory (works with any client that follows the `SKILL.md` convention, e.g. TRAE, Claude Code):

> `~/.trae-cn/skills/` is the user-level skills directory of TRAE China; other clients should use their own skills directories.

```bash
# TRAE
git clone https://github.com/YY-zs-1666/arknights-ui-style.git ~/.trae-cn/skills/arknights-ui-style

# Claude Code
git clone https://github.com/YY-zs-1666/arknights-ui-style.git ~/.claude/skills/arknights-ui-style
```

### How it works

1. **Step 0 · Industry routing**: describe the industry → routed to a faction (healthcare → Rhine Lab, logistics → Rhodes Island, heavy industry → Victoria…)
2. **9 fixed intake questions + ≥10 client-background questions** (see `references/10-intake-questions.md`): page type → style (strength A/B/C + faction + light/dark) → core content → viewport → primary action → brand constraints → states & data → deliverables → background; plus at least 10 dynamically tailored client-background questions every call (not counted in the fixed 9, mandatory even when the user asks for defaults)
3. **Design agreement confirmation table**: all choices summarized for the user; building starts only after explicit confirmation
4. **Build → first pass**: `style_lint.py` 0 issues + quality checklist + background check (consoles also run `fluid_audit.py`)
5. **Second pass**: walk through `references/12-mistake-log.md` item by item and re-run the first-pass audits
6. **Delivery**: design agreement, background source, tokens / components / states, and audit conclusions

### Backgrounds (intake #9, pick one)

| Option | Behavior |
|---|---|
| **A No background** (only if explicitly chosen) | Solid color / paper feel / geometric texture only; no image background allowed |
| **B Use an existing background** (default) | Pick from `assets/bg/<faction Chinese name>/` by faction & page theme (specify a file or let it recommend; if the library has no suitable image, fall back to C); a custom local library path is also accepted |
| **C Generate a new background** | Generate from the faction & page theme (industry scene + faction color + negative space + no text/watermark/UI/people, 16:9), saved back to `assets/bg/<faction Chinese name>/<key>-NN-<slug>.webp` for reuse |

Current library: 58 16:9 webp images (~5.1 MB) across 10 factions — Aegir / Laterano / Leithanien / Victoria / Ursus / Kjerag / Iberia / Rhodes Island have 5 each, Yan has 7, Rhine Lab has 11; named `<key>-NN-<slug>.webp` (e.g. `aegir-01-deepsea-station.webp`, `rhodes-02-logistics-bay.webp`), all free of text and watermarks.

In-page rules (see `references/13-background-images.md`): copy next to the output HTML or into `assets/` and reference by relative path; overlay a scrim so body text contrast stays ≥ 4.5:1; background layer `z-index:0`, `pointer-events:none`, `aria-hidden`; never cover loading screens / modals / navigation; hide or weaken on narrow screens; no absolute paths, external URLs or base64 inlining.

### Auditing

Requirements: Python 3.9+; the console fluid audit needs a local Edge or Chrome (headless).

```bash
# 1) Style lint — expect: checked N file(s), 0 issue(s)
python scripts/style_lint.py <html-or-css-file-or-dir>

# 2) One-shot fluid conversion for legacy console pages (CSS only, writes a new file)
python scripts/fluidify_console.py in.html out.html

# 3) Console fluid audit — expect: RESULT: PASS
python scripts/fluid_audit.py out.html --widths 1920,1440,2560,3840
```

Checks: `border-radius` may only be `0 / 50% / var(--ak-radius-pill)`; hex colors must come from `tokens.css` / `factions.css`; fonts must use `var(--ak-font-*)` or approved stacks; no emoji in visible text. See `eval/rubric.md` for the scoring rubric.

### License & disclaimer

- Author: [@YY-zs-1666](https://github.com/YY-zs-1666) · Repository: https://github.com/YY-zs-1666/arknights-ui-style
- This repository contains **no official Arknights game assets** (illustrations, screenshots, icons, textures, fonts or audio); all icons, illustrations and interfaces are original redraws.
- All background images in `assets/bg/` and product illustrations in `assets/templates/` are original AI-generated scenes/artwork with no game characters, logos or watermarks.
- Templates load no external images, fonts or audio; ambient music is synthesized with WebAudio, and locally added audio files (`*.mp3`, etc.) are excluded by `.gitignore`.
- Arknights and all related names, characters and visual elements are trademarks of Hypergryph. This project is unofficial and non-commercial, and all outputs are original stylized interfaces for study and research only.
- Code and documentation are released under the MIT License — see `LICENSE`.
