# 17 · 移动 App 组件与布局（移动端视觉层）

> 定位：从 33 张移动 App 界面参考图中**只提取组件类型与布局结构**；移动端（`.ak-phone` 作用域）采用本 skill 的移动端视觉层（去描边、圆角阶梯、柔投影、阵营皮肤 + 实景纹理、图标底栏），网页 / 桌面 / 控制台仍保持原方舟直角体系。
> 来源纪律：参考图的**粉彩渐变、毛玻璃、荧光色、3D 插画、实物照片**不进入本 skill；圆角按第 4 节固定阶梯取值，不照搬参考图配色。只保留「有哪些组件、放在哪、怎么交互」。
> 实现位置：`assets/components/arknights-components.css` 的「Mobile App Patterns」与末尾「Mobile App Visual Layer (v1.3)」段；完整 33 屏示例见 `assets/components/mobile-screens.html`（每屏含阵营、实景纹理、底栏变体），另见 `showcase.html` 末尾三个手机画框。

## 1. 组件清单（结构 → 方舟实现）

### 1.1 外壳与导航

| 组件 | 结构 | 类名 | 要点 |
|---|---|---|---|
| 手机画框 | 390px 预览框、内滚动、深色硬阴影 | `.ak-phone` / `__body` / `--flush` | 仅用于演示与移动端预览；真实页面直接铺满视口 |
| 应用顶栏 | 返回方钮 + 中文标题 + 英文微标签 + 右侧操作 | `.ak-appbar` / `__title` / `__sub` | 复用 `.ak-iconbtn` 作为方钮；标题 18px 800 |
| 大标题 | 中文粗标题 + 英文/日期微标签（衬线阵营自动跟随 `--ak-font-display`） | `.ak-bigtitle` | 30px 800，字距收紧 |
| 分段切换 | 两段/多段胶囊式切换（方舟化为直角分段） | `.ak-seg` / `__opt` / `is-active` | 选中 = 强调色实底 |
| 下划线页签 | 横排页签 + 2px 底部指示条 | `.ak-tabs` / `.ak-tab` / `is-active` | 可带 `.ak-tabs__count` 计数 |
| 底部导航 | 静置底栏，4–5 项，图标字符 + 文案，顶部选中条 | `.ak-tabbar` / `__item` / `__icon` | 移动端专用，桌面改用 `.ak-sidebar` |
| 浮动主按钮 | 方形强调色 FAB，硬投影 | `.ak-fab` / `--float` | 右下悬浮；按压下沉 2px |
| 吸底操作条 | 左侧价格/合计 + 右侧主按钮 | `.ak-stickybar` / `__price` | 墨黑底，常驻详情/表单屏底部 |
| 底部面板 | 可复用 `.ak-drawer`（改底部滑出）或 `.ak-modal` | — | 确认/筛选面板 |

### 1.2 卡片与容器

| 组件 | 结构 | 类名 | 要点 |
|---|---|---|---|
| 基础卡片 | 白底 + 发丝线 + 硬投影 | `.ak-card` / `--light` / `.ak-panel--flat` | 深色卡用 `.ak-panel--dark` |
| 指标卡 | 标签 + 英文微标签 + 大数字 + 涨跌 + 说明 | `.ak-kpi` / `__label` / `__en` / `__value` / `__delta` | 见 02-components 第 13 节 |
| 会员 / 通知横幅 | 左文案 + 大号等宽数值 + 右侧方形徽记，底叠斜纹 | `.ak-banner` / `__label` / `__value` / `__mark` | 变体 `--warn`（警示边）/ `--plain`（浅底） |
| 档案堆叠卡 | 三层错位卡片，顶层可点 | `.ak-deck` / `__card` / `--back1` / `--back2` / `__title` / `__meta` / `__add` | 用错位 + 灰阶区分层次，不用模糊 |
| 媒体主卡 | 深色底 + 扫描线/径向光 + 英文眉标 + 大标题 + 说明 + 角标 | `.ak-mediacard` / `__eyebrow` / `__title` / `__desc` / `__chip` | 用来承载商品/内容主视觉；不放大图 |

### 1.3 数据展示

| 组件 | 结构 | 类名 | 要点 |
|---|---|---|---|
| 指标卡 / 涨跌 | 见上 | `.ak-kpi` / `__delta--up/down/flat` | 数字等宽、单位次要 |
| 迷你柱图 | 柱列 + 高亮柱 + X 轴标签 | `.ak-bars` / `__col` / `__fill` / `__label` | 高亮柱用强调色，其余灰阶 |
| 环形进度 | conic-gradient 环 + 中心值 + 说明 | `.ak-ring` / `__value` / `__label` | 单屏 ≤4 个 |
| 点阵热力图 | 14 列方格矩阵，两级点亮 | `.ak-heat` / `i.is-on` / `i.is-hi` | 用方块不用圆点 |
| 时间线 | 圆点 + 标题 + 时间 + 说明 | `.ak-timeline` / `__item` / `--done` / `--active` | 账单/流水/日志通用 |
| 音频波形条 | 方形播放钮 + 波形竖条 + 时长 | `.ak-wave` / `__play` / `__bars` / `__time` | 已播段用强调色 |
| 键值列表 | dt/dd 行式字段 | `.ak-desc` / `__row` | 详情参数、批次信息 |
| 进度条 | 轨道 + 填充 | `.ak-progress` / `__bar` | 不确定态用 `.ak-progress--indeterminate` |

### 1.4 表单与选择

| 组件 | 结构 | 类名 | 要点 |
|---|---|---|---|
| 搜索栏 | 左侧 2px 墨线 + 输入 + 深色方形执行钮 | `.ak-search` / `__input` / `__btn` | 悬停执行钮转强调色 |
| 筛选标签条 | 可横滑 chips，选中墨黑实底 | `.ak-chips` / `.ak-chip--filter` / `is-active` | 状态文字用 `.ak-chip` 语义变体 |
| 日期选择条 | 周几 + 等宽日期数字，选中强调色实底 | `.ak-datestrip` / `.ak-datepill` / `is-active` | 预约、排班通用 |
| 时间槽网格 | 3 列时段按钮，禁用加删除线 | `.ak-timeslots` / `.ak-slot` / `is-active` | 禁用态降灰 + line-through |
| 数量步进器 | 方形 − / 等宽数值 / + | `.ak-stepper` / `__btn` / `__value` | 边框分隔，不描圆 |
| 规格选择 | 等宽规格按钮，选中墨黑实底 | `.ak-sizes` / `.ak-size` / `is-active` | 缺货加 disabled |
| 表单字段 | 标签 + 英文微标签 + 控件 + 提示/错误 | `.ak-field` / `__label` / `__hint` / `__error` | 错误态配 `.ak-input--error` |
| 聊天输入条 | 输入 + 强调色方形发送钮 | `.ak-chatbar` / `__input` / `__send` | 与聊天气泡配对 |

### 1.5 商品、列表与社交

| 组件 | 结构 | 类名 | 要点 |
|---|---|---|---|
| 商品卡 | 方形图台（扫描线底）+ 角标 + 名称 + 卖点 + 价格 + 加购方钮 | `.ak-product` / `__media` / `__badge` / `__title` / `__meta` / `__price` / `__add` | 图台用条纹底 + 字符/编号占位，不放实物照片 |
| 双列商品网格 | 2 列等宽 | `.ak-products` | 窄屏 2 列、≤360px 降 1 列 |
| 列表行 | 方形头像/序号 + 标题 + 副文案 + 右侧数值/角标 | `.ak-row` / `__icon` / `__title` / `__sub` / `__meta` / `is-selected` | 复用 02-components 第 6 节 |
| 头像组 | 重叠方形头像 + "+N" | `.ak-avatars` / `.is-more` | 统一 34px，重叠 -8px |
| 聊天气泡 | 左侧描边气泡 / 右侧墨黑强调边气泡 + 等宽时间 | `.ak-chat` / `.ak-bubble` / `--me` / `__time` | 不描圆角，靠左右与描边区分角色 |
| 状态标签 / 评分 | `.ak-chip` 语义变体；评分用数字 + `/ 5` 或 `.ak-chip` | `.ak-chip` | 不用 emoji 星号堆叠 |

### 1.6 状态与触控

- **状态**：空态 `.ak-empty`、骨架 `.ak-skeleton`（`--title` / `--block` / `--sm` / `--circle`）、加载 `.ak-spinner` + `.ak-btn.is-loading`、禁用 `disabled` / 降透明。
- **选中**：chips / 日期 / 时段 / 规格一律 `.is-active`；列表行 `.is-selected`；选中态必须同时有底色 + 文字变化，不只靠颜色。
- **触控尺度**：主按钮 ≥44px，图标方钮 36–40px，底栏项 ≥56px 宽，日期/时段 ≥36px 高，点击区不小于 44×44（可用透明 padding 扩展）。
- **无障碍**：仅图标按钮写 `aria-label`，所有可点击控件有 `:focus-visible` 2px 强调色描边，图表给 `role="img"` + `aria-label`。

## 2. 布局模式（L1–L7）

| 模式 | 骨架（自上而下） | 典型页面 | 用到的组件 |
|---|---|---|---|
| **L1 首页信息流** | 应用顶栏 → 搜索 → 筛选 chips → 横幅 → 双列商品/卡片网格 → 底部导航 + FAB | 商城首页、服务首页、工作台首页 | appbar / search / chips / banner / products / tabbar / fab |
| **L2 商品列表** | 顶栏 → 搜索 → chips → 双列商品网格（可加横幅） | 分类页、搜索结果 | search / chips / products |
| **L3 商品详情** | 顶栏 → 大标题 → 媒体主卡 → 键值参数 → 规格选择 → 价格 + 步进器 → 吸底操作条 | 单品详情、物资详情 | bigtitle / mediacard / desc / sizes / stepper / stickybar |
| **L4 预约 / 服务详情** | 顶栏 → 大标题 + 状态标签 → 概览双卡 → 页签 → 日期条 → 时间槽 → 吸底主按钮 | 预约、排班、服务下单 | tabs / datestrip / timeslots / stickybar |
| **L5 对话助手** | 顶栏 → 聊天气泡 → 输入条 → 头像组/成员 → 统计卡 | AI 助理、客服、指令终端 | chat / chatbar / avatars / kpi |
| **L6 数据仪表** | 顶栏 → 深色大指标卡 + 柱图 → 指标 Bento → 列表行 → 底部导航 + FAB | 运动、打卡、健康、监控 | kpi dark / bars / ring / row / tabbar |
| **L7 卡片堆叠** | 分区标题 → 三层堆叠卡（顶层可点）→ 次级内容 | 档案、收藏、待确认事项 | deck / product / kpi |

规则：
- 一屏只设 **1 个主视觉**（媒体主卡 / 深色大指标卡 / 大标题），其余降为白卡或灰底。
- 主操作只出现 **1 次**（吸底操作条或 FAB，二选一）。
- 底栏最多 5 项；FAB 只在首页/数据首页出现。
- 屏边距 16px、卡片间距 12px、卡片内边距 12–16px。
- 长内容屏必须吸底 CTA；列表/网格屏必须给空态与骨架态。

## 3. 禁止事项（参考图风格隔离）

- ❌ 圆角超出第 4 节阶梯（禁止参考图式 24–28px 大圆角堆砌、随意圆角）。
- ❌ 粉彩渐变 hero、柔光弥散阴影、毛玻璃 / backdrop-filter 玻璃卡。
- ❌ 荧光色、马卡龙色、多色并置；强调色只走阵营 `--ak-accent`。
- ❌ 3D 插画、实物产品图、emoji 作业务图标；图形占位用阵营实景纹理 + 角标 + `NO.xx` 序列号。
- ❌ 把本包的组件类名与 `.ak-*` 之外的第三方圆角组件混用。

## 4. 移动端视觉层（v1.3 定稿）

实现：`arknights-components.css` 末尾「Mobile App Visual Layer (v1.3)」段，所有选择器限定在 `.ak-phone` 作用域内，不影响网页 / 桌面 / 控制台。

### 4.1 质感规则

- **去描边**：卡片、面板、商品卡、媒体主卡、搜索栏、聊天输入条、步进器、筛选 chips、日期条、时间槽、规格、输入框全部取消 1px 描边；输入框改用底部细线。
- **柔投影**：卡片 `0 1px 2px rgba(11,11,13,.04), 0 8px 20px rgba(11,11,13,.08)`；小控件 `0 1px 2px, 0 3px 8px`；手机框 `0 34px 80px rgba(0,0,0,.55)`。
- **圆角阶梯**：手机框 30px；卡片 / 面板 / 媒体卡 / 横幅 16px；控件（输入、按钮、图标钮、时段、日期、规格、商品加购）12px；标签 chips 999px；底栏 24px；头像与圆形图标钮 50%；`--dock` 变体底栏贴底 0。
- **阵营皮肤 + 纹理**：`.ak-phone[data-ak-faction]` 决定配色；`style="--ak-phone-bg:url('../bg/<阵营>/<场景>.webp')"` 提供纹理层（`.ak-phone::before`，opacity .20）；媒体主卡 / 商品图台叠 `linear-gradient + url()` 实景。
- **底栏**：悬浮胶囊（左右底各留 12px、高 66px）或贴底栏（高 64–70px）；图标用 `assets/icons/*.svg` 内联 SVG（21px，线宽 2，方形端点）；文字 10px；选中项必须同时改变颜色与形状（胶囊 / 圆 / 指示条 / 圆点）。

### 4.2 图标底栏 6 变体

| 变体类名 | 样式 | 选中指示 | 参考来源 |
|---|---|---|---|
| `.ak-tabbar--pill` | 浅色悬浮胶囊 24px | 强调色柔底胶囊 + 强调色图标/文字 | 宠物服务、保险 |
| `.ak-tabbar--orbit` | 浅色悬浮胶囊 24px | 34px 实心强调色圆 + 反色图标 | 生鲜、订阅、投资 |
| `.ak-tabbar--flush` | 贴底浅色栏 64px | 顶部 26px 短指示条 + 强调色文字 | 医疗、学习、团队 |
| `.ak-tabbar--dark` | 深色悬浮胶囊（ink-800） | 强调色实底胶囊 + 反色文字 | 时尚电商、日记 |
| `.ak-tabbar--dock` | 深色贴底栏 70px + 中间留 62px 空位 | 半透明白胶囊；中间凸起 54px 圆形 FAB（`.ak-tabbar__spacer` 占位） | 运动健身 |
| `.ak-tabbar--dot` | 贴底浅色栏 64px | 强调色图标 + 底部 4px 圆点 | 设备、安全、学科 |

配套规则：带底栏的手机屏 `.ak-phone__body` 底部留白 112px（`:has(> .ak-tabbar)` 自动生效）；悬浮 FAB 位于底栏上方 96px；`--dock` 的 FAB 由 `bottom:40px` 压在栏中间。

## 5. 使用方式

1. 移动 App 载体或需要「App 式信息流 / 商品详情 / 预约 / 对话 / 数据仪表」骨架时，读本文 + `arknights-components.css` 的 Mobile App Patterns 段。
2. 结构直接参考 `showcase.html` 末尾三个手机画框（商城首页 / 物资详情 / PRTS 助理）；完整 33 屏（每张参考图一屏）见 `assets/components/mobile-screens.html`，按屏号对照复制骨架与组件组合。
2.1 质感基准：画廊 33 屏逐屏套用 `data-ak-faction` 阵营皮肤，并在 `.ak-phone` 上通过 `style="--ak-phone-bg:url('../bg/<阵营>/<场景>.webp')"` 接入纹理层（样式见 `.ak-phone::before`），媒体主卡与商品图台用 `background-image: linear-gradient(...), url(...)` 叠实景图；商品图台不再用单字母占位，改为角标 + `NO.xx` 序列号。新建移动屏应沿用这套「阵营皮肤 + 实景纹理 + 序列号」质感做法。
3. 颜色走阵营皮肤（`data-ak-faction`），字体走 `--ak-font-display`，深色页加 `.ak-ui--dark`。
4. 组件仍遵循 02-components 的通用硬规则与 08-quality-checklist 的验收项；本文只补充「组件类型 + 布局 + 触控」。
