# 02 · 组件规格与状态矩阵

> 移动 App 组件与布局模式（L1–L7、商品卡 / 详情 / 预约 / 对话 / 数据仪表）见 `references/17-mobile-app-layouts.md`，移动端（`.ak-phone` 作用域）使用 `arknights-components.css` 的 Mobile App Visual Layer（去描边、圆角阶梯、柔投影、6 种底栏变体），其余场景仍按本文方舟直角体系。

> 所有组件使用 `assets/tokens.css` 的 Layer 2/3 token；可直接复用 `assets/components/arknights-components.css` 的 `.ak-*` 类。

## 0. 通用硬规则

- **圆角 = 0**。除道具圆底板（50%）、头像（50%）、角标胶囊（pill）外，任何卡片/按钮/输入框/弹窗都必须是直角或切角。
- 描边只用 1px 发丝线或 2px 选中线；不用 3px 以上粗描边。
- 阴影用硬投影（`0 2px 0`）或无明显阴影；不要柔和的大范围弥散阴影。
- 选中态 = 青蓝（`--ak-accent`）或青蓝底 + 白字；悬停 = 提亮一档 / 显示青蓝左边线。
- 所有可点击控件必须带 `:focus-visible` 2px 青蓝描边。
- 中英双层：中文主标签 + 宽字距大写英文微标签。

## 1. 顶栏 `.ak-topbar`

| 项 | 规格 |
|---|---|
| 高度 | 48px（`--ak-topbar-h`） |
| 背景 | `--ak-ink-800`，可叠 1px 底部 `--ak-border-inverse` |
| 左 | 返回按钮 44×44，内含 `<` 折线（2px 白），右接 1px 竖分隔线 |
| 次左 | 主页按钮：多边形网络线框图标（六边形+节点连线），非实心房子 |
| 中/左 | 中文标题 16px 700 白色；可带英文微标签 `ARKNIGHTS` / `TERMINAL` |
| 右 | 次要按钮：36px 高、`--ak-ink-700` 底、白字、1px `--ak-border-inverse` |
| 变体 | 浅色顶栏：`--ak-paper-0` 底 + `--ak-ink-800` 字 + 底部发丝线 |

状态：default / hover（背景提亮到 ink-700）/ active（下沉 1px）/ disabled（文字 gray-500）/ 带角标（右上角 `.ak-badge`）。

## 2. 页签 `.ak-tabs` / `.ak-tab`

- 容器：水平排列，高 36px，底部分隔线 1px `--ak-border-hairline`。
- 未选中：透明底，`--ak-text-secondary` 14px；hover 文字变 `--ak-text-primary`。
- 选中：文字 `--ak-text-primary` 700；底部 2px 青蓝条；或青蓝实底 + 白字（主界面/任务顶部那种“黑块白字 + 蓝色小箭头”变体）。
- 可选：左侧小图标 16px；右侧计数角标（六边形或 pill）。
- 变体“黑底页签”：`--ak-ink-800` 矩形块 + 白字 + 底部青色三角指示（如任务界面的 `日常任务`）。

## 3. 按钮 `.ak-btn`

| 变体 | 底 | 字 | 边 | 用途 |
|---|---|---|---|---|
| primary | `--ak-accent` | 白 | 无 | 开始行动、确认、一键领取 |
| primary-hover | `--ak-accent-strong` | 白 | 无 | hover |
| secondary-dark | `--ak-ink-700` | 白 | 1px `--ak-border-inverse` | 取消、次级操作（深底上） |
| secondary-light | `--ak-paper-0` | ink-800 | 1px `--ak-border-strong` | 浅底次级操作 |
| ghost | 透明 | `--ak-text-primary` | 1px hairline | 轻量操作 |
| danger | `--ak-red-500` | 白 | 无 | 删除、危险确认 |
| toggle-pair | 两段矩形：选中段 `--ak-accent` 白字；未选中段 `--ak-ink-800` 白字 | | | 设置页 开启/关闭、每天一次/关闭 |
| cta-large | 高 44px、`--ak-accent`、左侧三角图标、右侧小字理智消耗 | | | `开始行动` |

尺寸：高 36px（`--ak-btn-h`），左右 padding 20px，字号 14px 700，字距 .02em；圆角 0。
状态：default → hover（提亮/边框青蓝）→ active（`translateY(1px)`）→ disabled（底 `--ak-gray-300`、字 `--ak-gray-500`、`cursor: not-allowed`）→ loading（右侧 3 点或 12px 扫描条）。

## 4. 面板与卡片

### `.ak-panel`（浅色面板）
- 底 `--ak-bg-panel`，1px `--ak-border-hairline`，圆角 0，`--ak-shadow-hard`。
- 标题条 `.ak-panel__head`：高 40px，`--ak-ink-800` 底 + 白字 14px 700 + 斜纹叠加（`.ak-stripes`）；右侧可放英文微标签。
- 内容 padding 16px。

### `.ak-panel--dark`（深色面板）
- 底 `--ak-bg-panel-dark`，1px `--ak-border-inverse`，白字；可叠扫描线。
- 用于 HUD、弹窗、深色列表。

### `.ak-card`（导航卡）
- 底 `--ak-bg-glass` + `backdrop-filter: blur(10px)`；或实底 `--ak-paper-0`。
- 标题 28–40px 700（可用 condensed 字族），英文微标签 10px 大写；右侧/背景放等距几何母题（六边形、芯片、楼块）。
- 右上角可挂角标；hover 时边框变青蓝并轻微左移 2px。

### `.ak-item`（道具格，最常用）
```
┌──────────────┐
│   ╭──────╮   │  88px 圆形底板：径向深底 + 2px 稀有度外圈
│   │ 图标 │   │  数量：右下角白字 12px + 深色描边（tabular-nums）
│   ╰──────╯   │  限时：底部 pill（时钟 + "7天"），绿色/红色
│  名称标签     │  名称条：深色 20px 高，白字 11px，居中截断
└──────────────┘
```
- 圆底板：`background: radial-gradient(circle at 35% 30%, #3a3a3e, #17171a 70%)`；外圈 `border: 2px solid var(--ak-rarity-N)`。
- 稀有度：1 灰 / 2 绿 / 3 蓝 / 4 紫 / 5 金 / 6 橙红。
- 网格：桌面 10 列、间距 12px；移动 5 列、间距 8px。

## 5. 角标与徽记 `.ak-badge`

| 类型 | 规格 |
|---|---|
| 通知数字（红/绿/橙） | 20px 高 pill 或六边形，白字 11px 700，`background: --ak-status-danger/success/warning`，可带 1px 深描边 |
| 六边形徽记 | 20–24px，`clip-path: polygon(50% 0, 100% 25%, 100% 75%, 50% 100%, 0 75%, 0 25%)`，用于任务计数、等级、理智 |
| 限时 pill | 高 18px，底 `--ak-green-500` 或 `--ak-red-500`，白字 10px，左侧 10px 时钟图标 |
| NEW 标签 | 高 16px，`--ak-orange-500` 底，白字 9px 700，字距 .1em |
| 状态点 | 6px 圆点，红=待办 / 绿=可收取 / 灰=无 |
| 位置 | 永远贴附在卡片/入口右上角，不遮挡主图形；数字最多 2 位，超过用 `99+` |

## 6. 列表行 `.ak-row`（任务/邮件/设置项）

- 高 52px，底 `--ak-bg-panel` 或 `--ak-bg-glass`，行间 1px 发丝线。
- 结构：`[左图标块 40×40 深底] [标题 14px 700 + 副标题 12px 灰] [右侧：进度/数值/开关/按钮]`。
- 任务行变体：右侧显示 `0/1` + 青蓝细进度条（4px）+ 青蓝箭头/棋子图标；完成态整行降饱和、右侧变勾选。
- hover：底色提亮或左侧出现 2px 青蓝条。

## 7. 进度条 `.ak-progress`

- 轨道 4px，`--ak-gray-300` 或 `rgba(255,255,255,.18)`；填充 `--ak-accent`，直角。
- 可选刻度：每 25% 一条 1px 深色竖线。
- 百分比文字：右侧 12px `tabular-nums`；大号版本（加载）可用 10px 宽字距英文微标签 + 百分比。
- 状态：normal / complete（填充变 `--ak-green-500`）/ paused（`--ak-gray-400`）/ error（`--ak-red-500`）。

## 8. 弹窗 `.ak-modal`

- 遮罩 `--ak-bg-scrim`（rgba(11,11,13,.78)）。
- 面板：最大宽 560px，直角，浅底 `--ak-paper-0` 或深底 `--ak-ink-900`，1px 描边，`--ak-shadow-float`。
- 头部：黑色条 + 白字标题 + 右上 `×` 关闭；底部：右对齐按钮组（次要在左、主按钮在右）。
- 可选切角（`.ak-chamfer`）；标题下方可放 1px 分隔线 + 英文微标签（如 `CONFIRM`）。
- 状态：open（淡入 + 上移 4px）/ closing（反向 120ms）/ loading（按钮禁用 + 进度条）。

## 9. 表单控件

| 控件 | 规格 |
|---|---|
| 复选框 `.ak-check` | 18×18，直角，1px `--ak-border-strong`；选中 = `--ak-accent` 底 + 白勾；disabled 降透明 |
| 开关 `.ak-switch` | 建议直接用 toggle-pair 两段矩形（更符合原作）；或用 40×20 直角轨道 + 方形滑块 |
| 输入框 `.ak-input` | 高 36px，直角，1px hairline，底 `--ak-paper-0`；focus 2px 青蓝；placeholder gray-400 |
| 下拉 `.ak-select` | 同输入框，右侧 12px 三角；展开面板直角 + 硬投影 |
| 滑块 `.ak-slider` | 轨道 4px，滑块 12×20 直角矩形，青蓝 |

## 10. 状态矩阵（所有组件交付前逐格确认）

| 组件 | default | hover | active | focus-visible | selected | disabled | loading | empty | error |
|---|---|---|---|---|---|---|---|---|---|
| 顶栏按钮 | ✓ | 提亮 | 下沉 1px | 青蓝 2px | — | 灰字 | — | — | — |
| 页签 | ✓ | 字变深 | — | 青蓝 2px | 青蓝条+粗体 | 灰字 | — | — | — |
| 主按钮 | ✓ | 深一档 | 下沉 1px | 青蓝 2px | — | 灰底灰字 | 禁用+扫描条 | — | 红底/红边 |
| 次按钮 | ✓ | 边框青蓝 | 下沉 1px | 青蓝 2px | — | 降透明 | — | — | — |
| 道具格 | ✓ | 外圈加亮 | 缩放 .97 | 青蓝 2px | 2px 青蓝外框 | 去饱和 | — | 灰色空槽 | — |
| 任务行 | ✓ | 提亮/左蓝条 | — | 青蓝 2px | 青蓝底条 | 灰字+勾 | — | “暂无任务” | 红字提示 |
| 角标 | ✓ | — | — | — | — | — | — | 隐藏 | — |
| 弹窗 | ✓ | — | — | — | — | 按钮禁用 | 骨架/进度 | 空态文案 | 红条提示 |
| 输入框 | ✓ | 边框变深 | — | 2px 青蓝 | — | 灰底 | — | placeholder | 2px 红边 + 红字 |

## 11. 新部件推导法（套件里没有的组件）

不要另起一套样式，按下面 6 步从固定规则推出来：

1. **它表示什么状态？**
   当前 / 选中 → `--ak-accent` 填充或 2px 青蓝描边；可操作 → 主 / 次 / 幽灵按钮；危险 → `--ak-red-500`；不可用 → 降饱和灰字；提示 → 绿 / 金 / 橙信号色，面积 ≤ 5%。
2. **能不能按？**
   能按的用直角块 + hover 提亮 + active 下沉 1px + focus-visible 2px 青蓝；纯展示容器用 1px 发丝线或硬投影，不加 hover 位移。
3. **有没有编号 / 计数 / 进度？**
   有就用 `tabular-nums` 排出来，中英成对（`0/1`、`LV 12`、`03/12`、`剩余 7 天`）；没有就不编。
4. **边界在哪？**
   1px 发丝线或 2px 选中线；深色底用 `--ak-border-inverse`；需要“角”就用 `clip-path` 切角，不用圆角；顶栏 / 标题条优先墨黑实底。
5. **怎么动？**
   从 `06-motion.md` 的 token 选：按下 90ms、hover 150ms、展开 220ms、大转场 320ms；不做弹跳、不做持续循环。
6. **回查四件事**
   补全第 10 节状态矩阵对应行 → `style_lint.py` 0 issue → 对照 `08-quality-checklist.md` → 与现有 12 类组件并排看，是否像同一套东西。

**示例：步骤条**（4 步流程）
每步 = 序号（mono 12px）+ 中文名（14px）+ 底部 1px 细线；当前步 = 青蓝底白字（或 2px 青蓝顶线）；已完成步 = 墨黑实心 + 白勾；未到步 = 灰字；可回退的步 hover 提亮并显示青蓝左条；步间用 `<` 折线箭头连接，不用圆点；根容器加 `aria-current="step"`。

## 12. 图表与统计卡（数据类页面补全）

### `.ak-stat` 统计卡

- 结构：**标签**（12px 灰，可配 10px 英文微标签）+ **大数字**（40–56px 700，`tabular-nums`）+ **变化**（12px，必须带参照：`+12% vs 上月`、`比上月少 3 条`）。
- 只放这三样：不塞 sparkline、迷你条、装饰图标；需要说明时加一行 12px 注释。
- 颜色：数字 `--ak-text-primary`；变化用 `--ak-green-500` / `--ak-red-500` / `--ak-text-secondary`；方向不能只靠颜色，加 `▲` `▼` 或 `+` `−`。
- 容器：直角，`--ak-bg-panel` + 1px `--ak-border-hairline` + 硬投影；深色底 `--ak-bg-panel-dark` + `--ak-border-inverse`。
- 排列：一排 3–4 个等高紧凑卡，或 1 个宽卡 + 2 个窄卡；避免整屏等大卡片网格。

### `.ak-chart` 图表

- **一个主图表**：占内容宽 ≥ 2/3、高 280–360px，是页面最用心的数据元素；其余数据用排序列表、细条、小表格，不并排第二个同尺寸图表。
- 网格：1px `--ak-border-hairline` 横线，无背景色块；坐标标签 10px 等宽灰字。
- 颜色：单系列默认 `--ak-text-secondary`（灰柱 / 灰线）；`--ak-accent` 只给最重要的那一根 / 当前月 / 目标线；多系列最多 2–3 个低饱和色，一个主导其余安静。禁止彩虹柱、发光柱、胶囊柱、红绿对比。
- 类型按数据选：趋势 = 折线，对比 = 柱状，占比 = 单条堆叠条或带细条的列表，单目标 = 进度条。
- 标注：关键点直接标 12px mono 数值；悬停显示 tooltip（直角深底白字）；数据点用 6px 方形，不用圆点。
- 状态：normal / hover（柱提亮或显示 tooltip）/ selected（2px 青蓝顶线或描边）/ loading（保留坐标轴 + 扫描条）/ empty（保留坐标轴 + 一句完整空态文案）/ error（红字提示 + 重试）。

状态矩阵补充：

| 组件 | default | hover | active | focus-visible | selected | disabled | loading | empty | error |
|---|---|---|---|---|---|---|---|---|---|
| 统计卡 | ✓ | 边框青蓝 | — | 青蓝 2px（可点卡） | 2px 青蓝左条 | 降饱和 | 数字骨架条 | 显示 `—` + 说明 | 红字 + 重试 |
| 图表 | ✓ | 柱/点提亮 + tooltip | — | 数据点 2px 青蓝环 | 选中柱 2px 青蓝顶线 | — | 坐标轴 + 扫描条 | 坐标轴 + 空态文案 | 红字 + 重试 |

## 浅色阵营「档案卡」组件（莱茵生命 ANALYSIS OS 风格）

参考莱茵生命《访问》特别映像的浅色界面素材（悬浮卡片 / 保密等级卡 / 组织架构图），用于象牙白、米色等浅色阵营的高级感信息卡，替代厚黑边 + 硬切角的通用 HUD 盒：

- **卡面**：半透明白色渐变（`rgba(255,255,255,.88) → rgba(247,243,238,.68)`）+ `backdrop-filter: blur(14px)` + **淡网格底纹**（1px 线 / 24px 格，透明度 ≈ .04）+ 暖棕柔和投影（`0 28px 74px rgba(74,52,34,.13)`），1px 细线描边（`rgba(17,17,17,.16)`），直角无圆角、不切角。
- **四角定位方块**：四角各 6px 黑色小方块（可用多层 `background: linear-gradient(...) left 11px top 11px/6px 6px no-repeat` 实现），呼应档案卡 / 胶片定位点。
- **黑色标签**：英文等宽大写微标签用黑底白字小标签（`background: var(--ink); color: var(--bg-panel); padding: 4px 10px`），左侧嵌 7px 橙色小方块；橙色只做小面积强调。
- **右上斜线**：1px 细斜线（`rotate(-42deg)`）+ 橙色 6px 方块端点，`::before` 实现，呼应档案卡斜线与橙色斜杠。
- **序号引导线**：`01` 大号橙色序号右侧接 1px 细线 + 末端 5px 黑色方块端点，模拟数据库指针。
- **内嵌详情面板 `.panel-box`**：白底半透明 + 1px 细线 + 左侧 2px 橙色竖条 + 右上 5px 小方块，替代深色边框盒子。
- **辅助浮卡**：同卡面语言但更小（宽 `clamp(210px,19vw,330px)`），标题为黑底小标签 + 右侧橙色代码；右下角斜纹条码状装饰（`repeating-linear-gradient(-58deg, ...)` 约 34×12px）；边缘向外伸出 1px 引导线 + 方块端点，形成 HUD 标注感。
- **信息分层**：主卡只放「主叙事 + 主操作」（标题 / 导语 / 切换 / 主按钮 / 核心指标），研究重点、规格参数、职责、岗位、联系目录、流程等放进独立辅助卡，避免把主卡塞满或页面空旷。
- **弹窗**：同步使用浅色渐变面板 + 细线描边 + 柔和投影，不再用硬切角。

## 阵营部门标志：英文缩写内嵌 ∞（莱茵生命 PV 风格）

参考莱茵生命 PV 各部门标志（CMPT CTRL / STRU / ORIG / NRG / ECO / SCIEN / BSN / DEF / ENG / HRI）：高大上英文缩写 + 内嵌无限符号 ∞ 作为连字（ligature），配黑 / 白 / 暖灰拼贴方块与细字副标题：

- **结构**：`.logo-word`（condensed 800 大写缩写）内嵌 `.logo-inf`（内联 SVG ∞，`viewBox="0 0 40 22"`，`fill:none; stroke:currentColor; stroke-width:3.6`，宽约 .8em 高 .46em，与字母基线对齐）；∞ 插入位置按缩写指定（如 `STR` + ∞ + `U`、`N` + ∞ + `RG`、`E` + ∞ + `CO`、`SC` + ∞ + `IEN`、`DE` + ∞ + `F`、`EN` + ∞ + `G`、`BS` + ∞ + `N`、`HR` + ∞ + `I`）；`ORIG` 用 ∞ 作为首字母（`∞RIG`）；`CMPT CTRL` 用两行锁排（上 `CMPT`，下 `∞ CTRL`）。
- **颜色**：浅底块用墨黑字 + 橙 ∞；墨黑块用纸白字 + 橙 ∞；选中态整块转橙、∞ 转墨黑。副标题 `.logo-cap` 用等宽大写全称（如 `ORIGINIUM ART SECTION`），字号极小、字距 .12em、透明度 .72。
- **拼贴方块 `.logo-tile`**：黑 / 纸白 / 暖灰（`#C8C2BA`）三色变体、每块带小幅旋转（`--trot: ±1deg`）、1px 墨线描边、硬偏移投影 `4px 4px 0 ink`；hover 上浮 1–2px、选中上浮 3px 且投影 `7px 7px 0 ink`；激活时整块橙底。
- **详情锁排 `.detail-logo`**：面板顶部放大版「缩写 + ∞」+ 右侧中文名 / 英文全称，下方接 1px 分隔线，再接描述与指标。
- 同一套组件同时用于研究部门（3 列网格）与职能服务部门（2 列网格，带中文小标 `.logo-cn`），保持全站部门识别一致。

## 立体纸卡与 PV 统一配色（莱茵生命）

- **调色板**：背景暖灰米白 `#E4DFD8`、纸白面板 `#F6F3EE`、墨黑 `#111111`、单点橙 `#E27414`（深 `#B85A08` / `#8A4306`）、暖灰 `#C8C2BA`；3D 场景背景 / 雾同步 `0xE4DFD8`，材质橙同步 `0xE27414`。WebGL 场景、加载遮罩、卡片、弹窗共用同一组 token。
- **立体纸卡**：主卡与辅助卡改为不透明暖纸渐变（`#FCFAF6 → #F0EBE3`）+ 网格 + 四角定位方块 + **1px 墨线描边 + 硬偏移墨影**（主卡 `8px 8px 0 ink`、辅助卡 `5px 5px 0 ink`）+ 柔和环境影；轻微平面旋转（主卡 `-0.35deg`，辅助卡按角落 `±0.8–0.9deg`，并入 `transform` 的 `rotate(var(--rot))`）；拖动中阴影加深到 `10px 10px 0 ink`。
- **3D 透视旋转**：默认角度朝向画面中心——位于左侧的卡片 `rotateY(+15deg)`（向右转），位于右侧的卡片 `rotateY(-15deg)`（向左转）；`perspective(1700px)` 主卡 / `1500px` 辅助卡，`transform-style:preserve-3d; backface-visibility:hidden`；窄屏居中卡片降到 `-8deg`。transform 顺序为 `perspective → translate → rotateY(--ry) → rotateX(--rx) → rotate(--rot)`；双击复位同时移除 `--ry/--rx` 回到位置对应默认角；视口钳制留 26px 余量以容纳 3D 投影放大。
- **分区拖动**：按指针在卡片内的位置判定模式（边缘带阈值 24%，取距最近边）：**中间区域**拖动 = 平移位置（`--dx/--dy` + 视口钳制）；**左右两侧边缘**拖动 = 绕 Y 轴左右旋转（`--ry = 起始角 + Δx × 0.35°`，钳制 ±82°）；**上下边缘**拖动 = 绕 X 轴俯仰（`--rx = 起始角 + Δy × 0.3°`，钳制 ±42°）。悬停时写入 `data-zone="yaw|pitch"` 切换 `ew-resize / ns-resize` 光标，拖动中为 `grabbing`；按钮 / 链接 / 输入控件不触发拖动。
- **内嵌面板 `.panel-box`**：白纸底 + 3px 橙左竖条 + `4px 4px 0 rgba(17,17,17,.14)` 硬影；主按钮加 `3px 3px 0 ink` 硬影，hover 反向橙影；拼贴感与 PV 的卡片 / 方块语言一致。

## 英文微文案堆砌装饰（PV 高级感）

参考莱茵生命 PV 幻灯片（`RHINE LAB / SYNTHESIZE INFORMATION / ANALYSIS OS`、`SECTION PROFILE`、`THE RESEARCH CONTENTS`、`RHINE LAB LLC.`、`NORTHERN SAMI` 斜印章、`[ ▨ ]` 括号符号、`POWERED BY RHINE LAB`、竖排小字）：用**低对比、小字号、等宽大写英文**堆叠氛围，不抢正文。

- **卡片内 `.ch-meta` 行**：kicker 下方一行等宽大写微文案，3 条短语用 `/` 分隔（如 `SECTION PROFILE / THE RESEARCH CONTENTS / RHINE LAB LLC.`），字号 `clamp(6.5px,.38vw,10px)`、字距 .14em、次级墨色；末尾接 `[ ▨ ]` 括号符号（墨色）与**斜印章 `.ch-stamp`**（condensed 800 大写 + 底部斜纹条码下划线，`rotate(-4deg)`，`margin-left:auto` 靠右）。每章短语不同，与章节主题对应。
- **辅助卡脚注 `.aux-foot`**：卡片底部虚线分隔 + `RHINE LAB LLC. / POWERED BY RHINE LAB` 极小微文案。
- **背景巨型描边字 `.deco-ghost`**：每章舞台中央一个超大 condensed 大写词（`RHINE / SCIENCE / ORGANIZATION / FACILITY / RESEARCH / ACCESS`），`color:transparent; -webkit-text-stroke: 1px rgba(17,17,17,.14)`，位于 3D 模型后方、卡片下方（`z-index:0`），随 `--vis` 淡入淡出；字号 `clamp(120px,15.5vw,360px)`，窄屏降到 `clamp(84px,24vw,180px)`。
- **侧边竖排英文 `.deco-vert`**：左侧贴边竖排等宽大写（`writing-mode:vertical-rl` + `rotate(180deg)`），内容为该章英文关键词链（`SECTION PROFILE // ... // RHINE LAB LLC.`），字距 .24em、透明度 ≈ .58，随 `--vis` 显隐；≤1100px 隐藏。
- **约束**：全部 `aria-hidden="true"`、`pointer-events:none`、`user-select:none`；只做氛围，不承载唯一信息；每章 1 组 meta + 1 个印章 + 1 个 ghost + 1 条竖排即可，避免视觉噪音；卡片文字区与 3D 主体保持清晰。

## 全黑褶片 ∞ 主视觉（对应莱茵生命标志）

浅米灰背景 `#EFECE6` 上横置**全黑**密集径向褶片 ∞，并在左右环心嵌入黑色 `+` / `−`，与莱茵生命标志（∞ 左环加号、右环减号）一一对应；首页、02 组织架构、05 联系我们三处 ∞ 统一使用该版本。

- **标志符号 `logoMarks(a, z)`**：左环心 `+`（横竖两条 `BoxGeometry` 交叉）、右环心 `−`（单条），臂长 `a×0.27`、线宽 `a×0.075`、厚度 `a×0.09`，位置 `x = ±0.56a`；材质 `markMat`（`MeshPhysicalMaterial`：近黑 `0x09090A`、`roughness .42`、`metalness .12`、`sheen .22`、`sheenColor 0xBDBDBD`、低 emissive）。
- **全黑褶片材质**：首页用 `MeshStandardMaterial`（`roughness .82`、`metalness .02`、明暗双色 `0x101012 / 0x08080A`，低 emissive，保证在现有棚灯下渲染为近黑而非灰白；避免高光/透明导致发灰）；02 / 05 直接用 `pleatedRibbon(curve, n, 0x0B0B0C, ...)`；背景仍为 `#EFECE6`，黑白对比对应标志图。
- **右环缺口（标志特征）**：莱茵生命 ∞ 标志在右环左上、靠近中心交叉处有一道断口。3D 中由 `gapInfo(a, k)` 计算断口中心（参数 `t=1.22` 处的曲线点，半径 `a×0.095`），`inGap(p, g)` 跳过落在断口内的褶片：首页实例化循环中 `continue` 并设置 `heroMeshA/B.count = cnt[0]/cnt[1]`；组织架构与联系页通过 `pleatedRibbon(..., { gap: gapInfo(a, k) })` 跳过；顶栏 `brand-mark` SVG 的 ∞ 路径同样在右环上端留出断口。
- 02 组织架构保留 4 颗珍珠节点与选中橙色节点、03 设施与 04 动态场景不变；05 保留中心橙色核心球与细环作为品牌橙点缀。

## 乳白褶片 ∞ 参数说明（历史版本）

以下为早期乳白半透明版本的参数记录，供浅色低对比方向复用（当前页面已改为全黑标志版）：

参考高调低对比的「乳白半透明褶片缎带 ∞」：浅米灰背景 `#EFECE6` 上横置 ∞，由密集径向褶片组成，气质安静精密，禁止金属 / 霓虹 / 强反光。

- **几何**：伯努利双纽线 `x=a·cos t/(1+sin²t)`、`y=a·sin t·cos t/(1+sin²t)·k`，叠加 `z = zAmp·sin t` 让中心交叉两条带自然一前一后（避免穿插）；整体宽 ≈ 46vw、高 ≈ 宽 38–42%（`width 5.9, k 1.08, zAmp 0.16`），带体径向宽约为环宽 14–16%，相机 `fov 34`（章节切换时插值回 42）、正视角俯仰 < 5°，`lookAt.x ≈ -2.3` 把主体放到右侧避开左卡。
- **褶片**：`InstancedMesh` × 190 片（1920 视口下符合 140–240 道）；单片为 `BoxGeometry(1,1,1,8,2,1)` 沿径向做浅弧弯曲（`bow 0.11`）的薄板，局部基 `X=径向法线, Y=世界 Z 厚度, Z=切线`，相邻片绕径向轴 ±0.3 rad 交替倾斜形成风箱节奏；片长交替 ×(1±0.035) 形成 4–7% 带宽的细密波浪剪影；中心交叉附近无额外特效，靠 `zAmp` 分层 + 轻微暗部贴片。
- **材质**：`MeshPhysicalMaterial`，`roughness .76, metalness 0, sheen .18, sheenColor #FFF7EA, sheenRoughness .72, clearcoat 0, side DoubleSide`；用**明暗双材质**（`A 0x57524B` 褶峰 / `B 0x3C3934` 褶谷，低反照率配合现有高亮棚灯渲成乳白 `~#E9E2D7` 与暖灰 `~#C9BFB1`，避免高反照率过曝成纯白）；不启用 transmission 以保证性能与排序稳定。
- **灯光与背景**：沿用全局柔和棚光 + 两张 Hero 专用弱补光（`heroKey 0.16 / heroRim 0.06`，仅首页章节启用）；`scene.background / fog` 在 `t` 0.35→0.95 间由 `#EFECE6` 插值回页面底 `#E4DFD8`。
- **动画**：常态绕 Y ±3°、上下 0.07 世界单位、周期约 13s；鼠标视差 ±2° 带阻尼；入场 1.05s `opacity 0→1`、`scale .97→1`、上浮 0.16（由 `bootEl.hidden` 触发，重播加载会重放）；`prefers-reduced-motion` 直接静止终态；窄屏（≤1100px）缩放 0.4 并上移避开底部卡片。
- **参数抽离**：`HERO = { width, bandRatio, pleats, depth, thickness, tilt, scallop, bow, zAmp }` 与 `makeHeroMat` 两个色值集中定义，便于替换或降级为预渲染透明素材。

## 黑色隐藏档案界面（PV 后半段暗调）

- **入口**：顶栏黑色按钮「隐藏档案」（`.btn--dark`）+ 页脚链接 `#footArchive`；点击打开全屏 `#archive`（z-index 90，锁定页面滚动）。
- **视觉**：近黑底 `#070709`、暖白字 `#EDE8E0`、灰字 `#A9A29A`、警示橙红 `#FF5A2A / #FF8A5C`；细网格 + 扫描线纹理；等宽大写英文标签（`RHINE LAB // CLASSIFIED ARCHIVE`、`CLEARANCE LV.5 REQUIRED`、`ENCRYPTED / SEALED`）；标题超大黑体；档案行两列网格（大号序号 + 英文代号 + 中文说明 + 描边状态徽章）。
- **交互**：底部提示「继续滚动以尝试访问」+ 进度条（`0 / 2 → 1 / 2 → 2 / 2`）；滚轮 / 触屏滑动 / ↓ / 空格累计两次（420ms 防抖）后弹出 `ACCESS DENIED / 权限不足`（红橙警示框、锁图标、错误码 `ERR 0x403 · CLEARANCE LV.5 REQUIRED · INCIDENT LOGGED`、抖动动画）；支持返回列表、Esc / 关闭 / 退出恢复原滚动位置与焦点。

## 悬浮音乐播放器（右下角常驻）

- `position:fixed` 右下角 `z-index:50`，墨黑底 + 橙色 5px 硬影 + 橙色播放键；显示曲名 `ANALYSIS OS // AMBIENT 01`、状态文字与 6 条均衡器柱（播放时错峰动画）。
- 单文件离线：用 WebAudio 程序化合成环境音（三路三角波 pad 经低通 + LFO、16 步五声音阶正弦拨音），首次点击才创建 `AudioContext`；播放 / 暂停切换 gain 渐入渐出与图标；页面隐藏时停掉定时器；无 AudioContext 时按钮禁用并提示；初始化失败有 try/catch 兜底。
- 播放器避开右下辅助卡：`.aux--rb` 底部上移 `clamp(52px,3.8vw,72px)`；移动端只保留播放按钮。

## 滚轮翻页动效

- 每次滚轮 / 键盘翻页触发三线扫描擦除（`.page-wipe`：橙色中线 + 墨色柔带 + 细橙线，下翻自上而下、上翻自下而上，约 1000ms / 860ms / 760ms）+ 相机推拉冲击（`gl3.kick()` 1000ms 内 z 轴推近 1.35 再回落）+ 页面滚动改为自研 1000ms `easeInOutCubic` 缓动（`scrollToY`，滚轮锁 1120ms）+ 卡片进出加强（主卡位移 78px / scale 0.92 / blur 10px；辅助卡 34px / 0.94 / 8px）；`prefers-reduced-motion` 下擦除、冲击与缓动滚动全部关闭。
- **卡片元素分段出现**：章节激活时给 `.chapter` 加 `is-stagger`（约 1.9s 后移除，切章重触发），`.ch-copy > *` 按子元素顺序以 80ms 间隔依次 `rlStagger`（660ms：opacity 0→1、translateY 22px→0、blur 5px→0，首个延迟 70ms），辅助卡子元素从 300ms 起每 70ms 依次出现；首屏在 boot 结束后触发；截图 / 无动画状态默认内容可见。

## 乳白半透明分子模型（01 研究领域 3D）

参考莱茵 PV 的乳白玻璃分子模型：球体与连杆均为**乳白半透明**（非实心白、非饱和橙），带柔和内透光与高光边缘。

- **材质 `matMilky`**：`MeshPhysicalMaterial` — `color 0x9A9186`（低反照率避免高光棚灯下过曝成死白）、`roughness .14`、`metalness 0`、`transparent: true`、`opacity .74`（核心 `.78`、连杆 `.52`）、`clearcoat .85 / clearcoatRoughness .1`、`sheen .35`、`emissive 0x2E261D`；球体与连杆共用同一材质工厂，靠透明度与清漆高光形成磨砂玻璃 / 乳白树脂质感。
- **节点**：6 颗乳白半透明大球（`milkyOrb`）+ 乳白卫星小球 + 半透明连杆；默认轨道环改为米白半透明（`0xEDE6DA`, opacity .55），仅选中部门球体与环切换为琥珀橙（opacity .86 / .95）作为交互态；中心核心球同为乳白半透明，核心环米白细环。

## 右侧章节索引导航（scene-nav）

- 固定在右侧垂直居中的浅色纸卡面板（`z-index:48`、`pointer-events:auto`、1px 墨线 + `4px 4px 0` 硬影 + 切角），不再只显示小横线：顶部 `CONTENTS / 章节索引` 标题（橙色方块），中间 6 行可点击章节（序号 `00–05` + 橙/墨横线 tick + 中文名 + 英文小标），底部 `00 / 05 · 当前章节` 计数；左侧 2px 进度轨随滚动填充。
- 每行最小高度 30–42px、整行可点（`cursor:pointer`），hover 左移 3px + 墨色左边线 + 浅灰底，active 行为橙色左边线 + 浅橙渐变底 + 橙色序号/加长横线 + 深墨加粗中文名；`:focus-visible` 橙色描边。
- ≤1100px 折叠为紧凑序号 + 短横线胶囊（隐藏标题/名称/计数），仍可点击跳章；`setActiveCh` 同步 `#snCur` / `#snCurName` 与 `is-active`。

## 3D 场景防穿模要点（全章通用）

- **∞ 交叉**：`infCurve(a, ys, za)` 必须给 `za`（Z 向摆幅），使两股带在中心交叉处前后分离；`2×za` 需大于带宽方向厚度（含 tilt 后的投影）并留 0.2 余量：hero `zAmp .3`（depth .36）、组织架构 `za .22`（depth .22）、联系页 `za .22`（depth .24）。
- **球棍分子**：连杆用 `bondTrim(a, b, ra, rb, r, mat)` 按球半径裁短，两端各留 0.012 间隙；不要缩放球体（选中只变色，不放大），也不要给节点加独立上下浮动，否则会重新穿入连杆。
- **贴带节点**：不要放在曲线中心线上；沿 Z 向前偏移（`p.z + 0.78`），光环放 XY 平面（不倾斜），引线从光环外缘（半径 +0.02）起步；沿曲线流动的粒子同样偏移到带前（`z + 0.46`）。
- **核心球 / 环**：中心球与环放到 ∞ 前方 `z = 0.95`（球半径 .46、环半径 .82），确保球背面 > 带前表面。
- **同心环组**：玻璃环与琥珀环分层排布（玻璃 5 层 `[-1.8..1.8]`、琥珀 4 层夹在中间 `[-1.35..1.35]`，垂直间距 0.45 > 管径和），立柱外移到环外半径，粒子放最外圈。
- **弧线组**：同心但半径差大于管径和（2.75/.24、1.92/.05、3.5/.05），节点统一浮在弧前 `z≈.62`，不再嵌入弧体。

## 可拖动卡片交互

- 主卡与辅助卡均可鼠标自由拖动：`pointerdown` 记录起点与当前 `--dx/--dy`，`pointermove` 更新自定义属性，CSS `transform` 合并偏移；拖动中加 `.is-dragging`（`grabbing`、`z-index` 提升、阴影加深）。
- 视口钳制：用 `getBoundingClientRect()` 减去当前偏移得到自然位置，将偏移限制在视口内（四周 8px）。
- 双击卡片（非按钮 / 输入控件处）复位 `--dx/--dy` 为 0。
- 跳过 `touch` 指针（保留页面滚动）与卡片内可交互控件（按钮 / 链接 / 输入 / 下拉 / 标签）；卡片角落放低对比 `⠿ DRAG` 提示；卡片元素设 `transition: none` 保证拖动跟手。

---

# 13–25 · 扩展组件（数据展示 / 反馈与叠加层 / 布局与导航）

> 以下组件与前述 12 类同源：`.ak-*` 前缀、0 圆角、1px 发丝线、硬投影、只消费 Layer 2/3 token；实现在 `assets/components/arknights-components.css`，可复制 HTML 结构见 `assets/components/showcase.html` 末尾「Extended」各节。

## 13. KPI 指标卡 `.ak-kpi`

| 项 | 规格 |
|---|---|
| 结构 | `.ak-kpi` > `.ak-kpi__head`（`.ak-kpi__label` + `.ak-kpi__en`）/ `.ak-kpi__value`（数值 + `.ak-kpi__unit`）/ `.ak-kpi__delta` / `.ak-kpi__foot` |
| 底与边 | `--ak-bg-panel` + 1px hairline + 左侧 2px 信号条（默认 `--ak-accent`） |
| 变体 | `--success` / `--warning` / `--danger` 改左侧信号条；`--dark` 深色面板 |
| 数值 | 等宽字体、32px 800、`tabular-nums`，禁止滚动数字假动画 |
| 涨跌 | `.ak-kpi__delta--up`（绿）/ `--down`（红）/ `--flat`（灰） |
| 状态 | 数值超长时保持单行，单位次要；无 loading 时用 `.ak-skeleton` 占位 |

## 14. 数据表格 `.ak-table`

- 外层 `.ak-table-wrap`（可横向滚动 + 1px 边框）；深色用 `.ak-table-wrap--dark`。
- `thead th`：墨黑底白字、窄体大写微标签、高 36px；`tbody td`：高 44px、底部发丝线。
- 行状态：hover 淡青底；`.is-selected` 淡青底 + 左侧 2px 青蓝内描边。
- 数值列加 `.is-num`（右对齐 + 等宽数字）；紧凑用 `.ak-table--compact`。
- 空数据不渲染空表格，改用 `.ak-empty`。

## 15. 键值列表 `.ak-desc`

- `dl` 结构：每行 `.ak-desc__row`（`dt` 窄体大写英文/字段名 + `dd` 值），上下 1px 发丝线。
- 用于档案著录、详情抽屉、参数说明；字段值含状态时嵌 `.ak-chip`。

## 16. 柱状图 `.ak-bars`

- `.ak-bars` 容器（高 140px，底部基线）> `.ak-bars__col` > `.ak-bars__fill`（内联 `style="height: N%"`）+ `.ak-bars__label`。
- 语义色：默认青蓝，`--success` / `--warning` / `--danger` / `--muted`；深色容器加 `.ak-bars--dark`。
- 必须有 `role="img"` 与 `aria-label` 说明数据含义；数据来自真实业务数值。

## 17. 环形进度 `.ak-ring`

- 通过内联 `--ak-ring-value: 0–100` 驱动 `conic-gradient`；中心 `.ak-ring__value`，下方 `.ak-ring__label`。
- 变体：`--success` / `--warning` / `--danger` 换环色；`--dark` 用于深色底。
- 尺寸固定 96px，单页不超过 4 个；无数据时显示 `—`。

## 18. 时间线 `.ak-timeline`

- `ol` 结构，每项 `.ak-timeline__item` > `.ak-timeline__marker` + 内容区（`.ak-timeline__time` / `__title` / `__desc`）。
- 状态：默认灰环、`.ak-timeline__item--done`（绿实心）、`--active`（青蓝环 + 3px 光晕）、`--danger`（红环）。
- 竖向连接线由 `::before` 生成，最后一项自动隐藏。

## 19. 状态标签 `.ak-chip`

- 高 22px、0 圆角、`--ak-text-caption` 600；默认青蓝淡底。
- 语义变体：`--neutral` / `--success` / `--warning` / `--danger`；`--outline` 改描边样式。
- 与 `.ak-badge` 分工：`.ak-chip` 用于状态文字，`.ak-badge` 用于计数/角标。

## 20. 提示条 `.ak-alert`

- 结构：`.ak-alert` > `.ak-alert__icon`（18×18 实心方块字符）+ `.ak-alert__body`（`.ak-alert__title` + 正文）。
- 变体：默认信息，`--success` / `--warning` / `--danger` 同时改左侧 2px 边与图标底色。
- 用于页内常驻提示；一次性反馈用 `.ak-toast`。

## 21. Toast `.ak-toast`

- 深色底（`--ak-ink-800`）+ 左侧 3px 语义色边 + 浮层阴影；结构含 `.ak-toast__icon` / `__body`（标题 + 描述）/ `.ak-toast__close`。
- 变体：`--success` / `--warning` / `--danger`；多条用 `.ak-toast-stack` 纵向堆叠、右对齐。
- 时长与出入场复用 `assets/motion.css` 的 toast token（`--ak-dur-toast-*`）。

## 22. 空状态 `.ak-empty`

- 结构：`.ak-empty__icon`（56×56 虚框字符）/ `__title` / `__desc`（≤34ch 完整一句话）/ `__action`（可选按钮）。
- 文案必须说明「为什么空 + 下一步能做什么」，不得只写「暂无数据」。

## 23. 骨架屏 / 加载 `.ak-skeleton` · `.ak-spinner`

- `.ak-skeleton` 基础条，修饰：`--sm`（10px 短条）、`--title`（22px 标题条）、`--block`（96px 区块）、`--circle`（44px 圆）；深色加 `--dark`。
- 组合多个用 `.ak-skeleton-group`；扫光动画 1.2s，`prefers-reduced-motion` 下停用。
- 按钮加载态：`.ak-btn.is-loading`（文字透明 + 旋转指示器 + 禁点击）。
- 进度条不确定态：`.ak-progress--indeterminate`；独立指示器用 `.ak-spinner`（`--sm` / `--lg`）。

## 24. Tooltip `.ak-tooltip`

- 用 `data-ak-tip="文案"` 提供内容，`:hover` / `:focus-visible` 显示；默认在上方，`.ak-tooltip--bottom` 改到下方。
- 仅用于补充说明，不得承载唯一关键信息；移动端不建议依赖。

## 25. 抽屉 `.ak-drawer`

- 结构：`.ak-drawer`（遮罩 `--ak-bg-scrim`）> `.ak-drawer__panel`（右侧 420px，`.ak-drawer--left` 改左侧）> `__head`（墨黑标题栏）/ `__body`（可滚动）/ `__foot`（按钮右对齐）。
- 用于详情、表单、二次确认；关闭需支持 Esc 与点击遮罩。

## 26. 应用外壳与侧边栏 `.ak-shell` · `.ak-sidebar`

- `.ak-shell`：232px 侧栏 + 自适应主区；`.ak-sidebar` 墨黑底白字，含 `.ak-sidebar__brand`（`.ak-sidebar__logo` + `__meta`）/ `.ak-nav` / `.ak-sidebar__foot`。
- 导航项 `.ak-nav__item`：高 40px，hover 提亮到 `--ak-ink-700`，`.is-active` 加左侧 2px 青蓝内描边 + 加粗；可嵌 `.ak-nav__icon` 与 `.ak-nav__badge`；组标题 `.ak-nav__group`。
- ≤640px 侧栏隐藏，改用 `.ak-tabbar`。

## 27. 响应式栅格 `.ak-grid`

- `.ak-grid` 基础网格 + `--2` / `--3` / `--4` / `--auto`（`auto-fit minmax(220px,1fr)`）。
- 断点：≤900px 四列/三列降两列；≤640px 全部降单列。

## 28. 面包屑 `.ak-breadcrumb`

- `.ak-breadcrumb__item`（按钮或链接）+ `.ak-breadcrumb__sep`；当前页加 `aria-current="page"`（加粗、不可点）。

## 29. 步骤条 `.ak-steps`

- `ol` 结构，每项 `.ak-step` > `.ak-step__idx`（24px 方框序号）+ `.ak-step__label` + `.ak-step__line`。
- 状态：默认灰、`--done`（绿实心）、`--active`（青蓝实心 + 加粗）、`--danger`（红实心）。
- ≤640px 自动隐藏文字标签只留序号与连接线。

## 30. 移动端底部 Tab `.ak-tabbar`

- 高 56px、墨黑底；每项 `.ak-tabbar__item`（图标字符 + 文案），`.is-active` 顶部 2px 青蓝内描边加粗。
- 仅用于移动端外壳，桌面对应 `.ak-sidebar`。

## 31. 页脚 `.ak-footer`

- 墨黑底 + 顶部反色发丝线；含 `.ak-footer__brand`（窄体大写）、`.ak-footer__links`、版权/编号走等宽字体。

## 32. 表单包装与补充控件 `.ak-field` · `.ak-textarea` · `.ak-select`

- `.ak-field` 纵向组合 `.ak-field__label`（可带 `<small>` 英文微标签）/ 控件 / `.ak-field__hint` 或 `.ak-field__error`；错误态输入框加 `.ak-input--error` 且 `aria-invalid="true"`。
- `.ak-select` 叠加在 `.ak-input` 上，去掉原生箭头改用 CSS 双三角。
- `.ak-textarea` 最小高 88px、可纵向拉伸；`.ak-input:disabled` / `.ak-textarea:disabled` 统一灰底禁用。

## 33. 既有组件状态补充

| 组件 | 新增状态 / 变体 |
|---|---|
| `.ak-btn` | `.is-loading` 加载态（文字透明 + 旋转指示器） |
| `.ak-tabs` | `.ak-tabs__count` 页签计数小红点 |
| `.ak-row` | `.is-selected` 选中（淡青底 + 左侧 2px 青蓝内描边），深色行同样适配 |
| `.ak-card` | `.ak-card--light` 浅色卡片（纸白底 + 墨字 + 硬阴影，hover 青蓝边） |
| `.ak-panel` | `.ak-panel--flat` 去除硬投影 |
| `.ak-progress` | `.ak-progress--indeterminate` 不确定进度条 |
| 分隔 | `.ak-divider` / `.ak-divider--inverse` |

> 新增组件遵循「2 个真实页面用到才进入组件库」原则；展示页仅作可视化与结构对照，禁止在成品中引入展示页专用样式。

