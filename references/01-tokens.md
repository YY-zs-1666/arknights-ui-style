# 01 · 色彩与 Token 体系

> 数据来源：197 张 2712×1220 实机截图，按 121 张原生 UI 截图做 k-means 聚类（k=7~10）+ 高饱和像素色相聚类。所有 hex 均为实测近似值，括号内为采样占比。可执行版本见 `assets/tokens.css`。
>
> **本文与 `tokens.css` 是罗德岛（默认）基础皮肤**；切换到医疗/科技/重工等其他行业时，先按 `00-industry-routing.md` 选阵营，再用 `assets/factions.css` 的 `[data-ak-faction]` 覆盖 Layer 2 语义 token（底色/面板/文字/强调色/标题字族），骨架与组件不变。

## 1. 全局色彩画像

对 16 张代表 UI 截图的聚合采样：

| 角色 | 实测主色（占比） |
|---|---|
| 深色层 | `#221D1E` 16.7%、`#4B4443` 14.4% |
| 浅灰/纸白 | `#D8D8D6` 13.0%、`#C5C6C4` 11.1%、`#E7E7E5` 8.6%、`#FEFEFD` 4.9%、`#F4F3F1` 3.2% |
| 中灰 | `#7D858B` 9.4% |
| 赭金/暖棕 | `#7F6653` 10.0%、`#B1A999` 8.6% |
| **高饱和像素仅占 5.1%** | 红 `#8E3728`、橙 `#BB5920`、黄 `#E3CD2F`、蓝 `#1D5AAD`、青 `#3999CF` |

**结论：约 80% 面积是灰阶/纸白/墨黑，彩色只出现在货币、状态、角标和角色立绘上。** 这是整个风格的第一约束。

## 2. 分屏实测（k-means 主色 + 高饱和主色）

| 界面 | 主色（占比） | 高饱和主色（占比） |
|---|---|---|
| 主界面 | `#565961` 19%、`#7B818A` 18%、`#2D2C2F` 17%、`#A2A6A9` 15%、`#E7E7E8` 13%、`#C4C5C6` 12%、赭金 `#AD8654` 6% | 赭金 `#A68053`/`#C0975C`、红 `#A15037`、黄绿 `#90A336`、蓝 `#3D79AB` |
| 仓库 | `#FDFDFD` 32%、`#878D94` 16%、`#595758` 15%、`#322C26` 12%、`#BDBAB3` 11% | 金 `#D8B443` 34%、暗金 `#927424` 28%、红 `#A7393A` 15%、蓝 `#53A6E1` 11% |
| 任务 | `#D8D8D8` 35%、`#FDFDFD` 19%、`#EAEAEA` 18%、`#303030` 14% | **青蓝 `#0795D5` 45%**、深青 `#1B6586`、蓝 `#2F8CB3`、金 `#8D7322` |
| 设置 | `#DFDEDD` 20%、`#CAC9CA` 19%、`#888A8E` 14%、`#ACAEB1` 13%、`#EFF0F1` 13%、`#323132` 12% | **蓝 `#0173A8` 57%**、`#216285`、`#3785AD` |
| 凭证交易所 | `#F3F3F2` 28%、`#595653` 20%、`#32312E` 19%、`#787674` 16%、`#B1B2B0` 13% | 青蓝 `#2392CA` 41%、橄榄 `#8C8F2A` 24%、红 `#9F3F35` 14%、亮黄 `#EECF0B` 13% |
| 公开招募 | `#5B5759` 27%、`#E9E6DD` 19%、`#817B75` 18%、`#B2A997` 13%、`#423C39` 12% | 棕 `#875D39`、金 `#CCA75E`、蓝 `#328DBD`、橙 `#F79A00` |
| 标题画面 | `#E8E9E9` 53%、`#3B3B39` 16%、`#5A5A59` 10% | 无高饱和色（仅黑色 Logo + 黄色线框多面体） |

高饱和像素按色相聚合（含立绘干扰，已按语义校正）：

| 色相 | 代表色 | 语义分工 |
|---|---|---|
| 青蓝 | `#079DE0` | 选中态、可操作、进度条、理智、代理指挥、通用凭证 |
| 蓝 | `#5273DF` | 常规信息、龙门币字标、招聘类资源 |
| 金/黄 | `#E0C234` / `#EECF0B` | 高级凭证、寻访十连、源石描边、高稀有度 |
| 赭金 | `#C78651` / `#AD8756` | 采购中心、招募、商业入口（唯一暖色大块） |
| 红 | `#BA5752` / `#A7393A` | 合成玉、紧急通知、禁止、Boss、BREAKING NEWS |
| 橙 | `#F79A00` / `#DC8C5B` | 任务角标、选中指示、活动提醒 |
| 绿 | `#4EAC72` / `#99B643` | 设施运转、可收取通知、限时时钟、当前章节标签 |
| 紫 | `#8E65EA` | 寻访参数模型、高稀有道具外圈 |
| 品红 | `#CB5876` | 寻访池装饰、活动主题 |

## 3. 三层 Token 表

规则：**组件只用 Layer 2/3，不直接写 primitive hex。**

### Layer 1 · primitive（`assets/tokens.css` 已实现）

| 族 | 值 |
|---|---|
| ink | `--ak-ink-1000 #0B0B0D`、`-900 #131114`、`-800 #1D1E20`、`-700 #2D2C2F`、`-600 #323132`、`-500 #4B4443` |
| gray | `--ak-gray-600 #565961`、`-500 #7B818A`、`-400 #9599A1`、`-300 #C0C2C6`、`-200 #D8D8D6`、`-100 #E9EAEB` |
| paper | `--ak-paper-100 #F3F3F2`、`--ak-paper-0 #FDFDFD` |
| blue | `--ak-blue-800 #07485C`、`-700 #0A607B`、`-600 #0173A8`、`-500 #0795D5`、`-400 #2392CA`、`-300 #10A7D6`、`-200 #53A6E1` |
| gold | `--ak-gold-700 #6B5618`、`-600 #8D7322`、`-500 #B68B37`、`-400 #D8B443`、`-300 #EECF0B`；`--ak-ochre-500 #AD8756` |
| red | `--ak-red-700 #6E241C`、`-600 #9F3F35`、`-500 #B3372E`、`-400 #BA5752` |
| green | `--ak-green-700 #2E6B45`、`-600 #3F8F5C`、`-500 #4EAC72`；`--ak-lime-500 #99B643` |
| purple | `--ak-purple-700 #4E3596`、`-600 #6E4FC2`、`-500 #8E65EA` |
| orange | `--ak-orange-500 #F79A00`、`--ak-orange-400 #DC8C5B` |

### Layer 2 · semantic

| Token | 取值 | 用途 |
|---|---|---|
| `--ak-bg-page` | gray-100 | 列表/设置类浅色页面底 |
| `--ak-bg-page-dark` | ink-800 | 战斗 HUD、深色页面底 |
| `--ak-bg-panel` | paper-0 | 浅色面板/卡片 |
| `--ak-bg-panel-dark` | ink-900 | 深色面板、标题条 |
| `--ak-bg-glass` | rgba(29,30,32,.72) | 半透明卡片（主界面导航卡、语音条） |
| `--ak-text-primary` | ink-800 | 浅底正文 |
| `--ak-text-secondary` | gray-500 | 次级说明 |
| `--ak-text-inverse` | paper-0 | 深底正文 |
| `--ak-border-hairline` | rgba(19,17,20,.16) | 浅底分隔线 |
| `--ak-border-inverse` | rgba(253,253,253,.22) | 深底描边 |
| `--ak-accent` | blue-500 | 主操作、选中、进度 |
| `--ak-accent-strong` | blue-600 | hover / 按下 |
| `--ak-accent-soft` | rgba(7,149,213,.14) | 选中底、进度槽高亮 |
| `--ak-rarity-1…6` | gray-400 / green-500 / blue-500 / purple-500 / gold-400 / orange-500 | 道具稀有度外圈 |
| `--ak-status-*` | info/success/warning/danger/premium | 角标与提示 |

### Layer 3 · component

| Token | 值 | 说明 |
|---|---|---|
| `--ak-radius-none` | 0px | **默认值**，所有面板/按钮/输入框 |
| `--ak-radius-circle` | 50% | 仅道具圆底板、头像、圆点 |
| `--ak-radius-pill` | 999px | 仅角标/计数胶囊/限时标签 |
| `--ak-stroke-hairline` | 1px | 分隔、描边 |
| `--ak-stroke-bold` | 2px | 选中态、道具稀有度环 |
| `--ak-shadow-hard` | `0 2px 0 rgba(11,11,13,.18)` | 卡片硬投影（不用大模糊） |
| `--ak-topbar-h` | 48px | 顶栏 |
| `--ak-tab-h` | 36px | 页签 |
| `--ak-btn-h` / `--ak-btn-h-lg` | 36px / 44px | 按钮 |
| `--ak-row-h` | 52px | 任务/列表行 |
| `--ak-item-plate` | 88px | 道具圆底板 |
| `--ak-badge` | 20px | 角标/六边形徽记 |

## 4. 字体 Token

| Token | 值 | 用途 |
|---|---|---|
| `--ak-font-sans` | Source Han Sans SC / Noto Sans SC / Microsoft YaHei / PingFang SC | 中文标题与正文 |
| `--ak-font-condensed` | Barlow Condensed / Oswald / DIN Condensed / Arial Narrow | 英文宽字距大写微标签、大数字 |
| `--ak-font-mono` | JetBrains Mono / IBM Plex Mono / Consolas | 编号、坐标、版本号、代码感读数 |

> 不要打包游戏原字体。上述均为开源/系统可得的近似替代。

## 5. 字号阶梯

| Token | px | 用途 |
|---|---|---|
| `--ak-text-micro` | 10 | 英文微标签（`NOTIFICATION`、`LV`、`EXP`），`letter-spacing: .14em`，全大写 |
| `--ak-text-caption` | 12 | 辅助说明、数量、英文副标 |
| `--ak-text-body` | 14 | 正文、列表、按钮 |
| `--ak-text-title` | 18 | 区块标题 |
| `--ak-text-heading` | 24 | 面板标题 |
| `--ak-text-display` | 40 | 导航卡标题、大号状态 |
| `--ak-text-giant` | 72 | 理智/等级/费用等核心读数（`tabular-nums`） |

## 6. 间距与密度

- 4px 基准：`4 / 8 / 12 / 16 / 20 / 24 / 32 / 40 / 48`
- 页面左右留白 16–24px；卡片内边距 12–16px；列表行高 52px；任务清单行距 4–6px
- 道具网格桌面 10 列、移动 5 列，间距 12px
- **密度原则**：大标题/大数字 + 极小英文注释 + 细分隔线，一屏信息多但层级清楚

## 7. 材质与纹理语法

| 纹理 | CSS 实现 | 用在哪 |
|---|---|---|
| 斜纹/半调条 | `repeating-linear-gradient(-45deg, rgba(255,255,255,.08) 0 2px, transparent 2px 6px)` | 黑色标题条、选中页签底、警示条 |
| 扫描线 | `repeating-linear-gradient(0deg, rgba(0,0,0,.18) 0 1px, transparent 1px 3px)` | 深色面板、HUD、主题皮肤 |
| 半调网点 | `radial-gradient(rgba(19,17,20,.14) 1px, transparent 1.2px)` + `background-size: 4px 4px` | 浅色页面底、卡片暗纹 |
| 网格/刻度 | `linear-gradient` 1px 线 + 24px 步进 | 档案页、地图、战术终端 |
| 切角 | `clip-path: polygon(0 0, calc(100% - 10px) 0, 100% 10px, 100% 100%, 10px 100%, 0 calc(100% - 10px))` | 大卡片、弹窗、Banner |
| 硬投影 | `box-shadow: 0 2px 0 rgba(11,11,13,.18)` | 卡片层级 |
| 毛玻璃 | `backdrop-filter: blur(10px)` + 半透明深底 | 主界面导航卡、浮层 |

## 8. 面积配比（硬约束）

```text
中性色（墨黑/灰/纸白）  ≈ 80%
功能色（青蓝为主）      ≈ 12%
信号色（红/金/绿/橙）    ≤ 5%   —— 只给状态、货币、角标
角色/主题插画（如需要）  ≤ 3%
```

超过这个比例就会变成“彩色游戏 UI”，不是明日方舟。

## 莱茵生命（rhine-lab）PV 校准值

- 背景 `--ak-bg-page: #E4DFD8`（暖灰米白）、面板 `--ak-bg-panel: #F6F3EE`（纸白）、次级文字 `#6B655E`、主橙 `--ak-accent: #E27414`、深橙 `#B85A08`、更深 `#8A4306`；新增 primitive 位于 `assets/tokens.css` 末尾（`--ak-rhine-*`：纸白层次 `#FCFAF6/#F7F4EF/#FBF8F3/#F0EBE3/#EFEAE2/#F8F5EF`、暖灰块 `#C8C2BA`、亮橙 `#F0802A`）。
- 浅色阵营做 PV 复刻时以素材截图取色为准，并把新色登记为 primitive（tokens.css）与阵营语义（factions.css）后再用于页面，保证 style_lint 零 issue。
- 3D 场景背景 / 雾与材质强调色同步 CSS token（莱茵：`0xE4DFD8` / `0xE27414`），避免页面与 WebGL 画布出现色差。
