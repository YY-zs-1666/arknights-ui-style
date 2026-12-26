# 06 · 动效与状态反馈

> 说明：实机截图为静态帧，时长与缓动为按行业惯例与界面气质给出的**推断值**，用于统一节奏，不代表官方数值。

## 1. 时长与缓动 Token

| Token | 值 | 用途 |
|---|---|---|
| `--ak-dur-instant` | 90ms | 按钮按下、勾选、开关切换 |
| `--ak-dur-fast` | 150ms | hover 变色、角标出现、页签切换 |
| `--ak-dur-base` | 220ms | 面板展开、弹窗淡入、列表项入场 |
| `--ak-dur-slow` | 320ms | 页面转场、大卡片入场 |
| `--ak-ease-snap` | `cubic-bezier(0.2, 0, 0, 1)` | 默认；快出慢停，机械感 |
| `--ak-ease-out` | `cubic-bezier(0.16, 1, 0.3, 1)` | 弹窗/抽屉入场 |

原则：**短、硬、不弹**。不要 spring/bounce，不要超过 400ms 的界面动效。

## 2. 交互反馈

| 交互 | 反馈 |
|---|---|
| 按钮 hover | 背景提亮一档（`--ak-accent` → `--ak-accent-strong`），90–150ms |
| 按钮 active | `transform: translateY(1px)`，90ms |
| 卡片 hover | 边框变 `--ak-accent`，内容左移 2px，150ms |
| 页签切换 | 青蓝指示条 150ms 横向滑到新位置 |
| 列表行 hover | 底色提亮 / 左侧 2px 青蓝条 150ms 展开 |
| 弹窗 open | 遮罩淡入 150ms + 面板淡入并上移 4px（220ms） |
| 弹窗 close | 反向 120ms |
| 进度条 | 宽度 220ms `--ak-ease-out`；加载条可用 1.2s 无限扫描线 |
| 角标出现 | 轻微缩放 0.8→1（150ms）或直接硬切（更终端感） |
| 通知闪烁 | 红色角标 1.2s 呼吸一次，不要高频闪烁 |

## 3. 可选：故障艺术主题层

来自鹰角 PV 的故障手法，**只用于标题、转场、活动主题页**，不要用在常规列表页：

| 效果 | 实现建议 | 用途 |
|---|---|---|
| 扫描线 | `repeating-linear-gradient` 叠加 + 轻微位移动画 | 深色面板、主题页底纹 |
| RGB / CMYK 分离 | `text-shadow: 2px 0 var(--ak-red-500), -2px 0 var(--ak-blue-500)` | 主题大标题，静态即可 |
| 像素排序 / 撕裂 | 小面积伪元素 + `clip-path` 错位条，按需触发 | 转场、Banner 边缘 |
| ASCII / Hex 纹理 | 低透明度等宽字符层 | 背景暗纹、加载页 |
| Data mosh 残影 | 低透明度副本 + `filter: blur(1px)` 偏移 | 标题字拖影 |

约束：
- 常规界面最多叠 **1 层**故障纹理，透明度 ≤ 0.15；不遮挡正文。
- 必须 `@media (prefers-reduced-motion: reduce)` 关闭所有位移/闪烁动画。
- 不要整页持续抖动。

## 4. 过渡模板

```css
.ak-btn,
.ak-tab,
.ak-row,
.ak-card {
  transition:
    background-color var(--ak-dur-fast) var(--ak-ease-snap),
    border-color var(--ak-dur-fast) var(--ak-ease-snap),
    color var(--ak-dur-fast) var(--ak-ease-snap),
    transform var(--ak-dur-instant) var(--ak-ease-snap);
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

## 5. 动效实现约束（不抢动画、不漏清理）

- **一个元素同一时间只让一个控制器拥有 `transform` / `translate`**；需要叠加两种运动时放进嵌套包装层（外层管入场，内层管按压）。
- 入场控制器约定返回 `play()` / `cancel()` / `destroy()`：创建不自动播放；显式触发播放；卸载或替换时调用 `destroy()` 移除监听。
- 交错入场间隔只用 **38 / 70 / 100ms** 三档；单个入场 ≤ 650ms，一个入场序列整体 ≤ 1s。
- 每个入场都有退出（约为进入时长的 2/3）；每个动效对应一次操作或状态变化，不做持续循环的装饰动画。
- 加载扫描条在 `prefers-reduced-motion` 下静止，但进度与百分比仍然可见；不要用装饰性数字滚动假装加载完成。
- 数字滚动（count-up）只用于真实数值变化；动画值加 `aria-hidden="true"`，另给静态目标文本；不要把每帧数值放进 `aria-live`。
- 监听 `prefers-reduced-motion` 的变化：中途切换也要立即取消位移、缩放、闪烁、循环，并呈现最终态。

## 6. 交互可达性（与动效联动）

- `:focus-visible` 2px 青蓝描边始终可见，不被 `overflow: hidden` 或 `clip-path` 裁掉；不要用 `outline: none` 且不补替代样式。
- 触控目标 ≥ 44×44：顶栏按钮 44px，列表行整行可点，图标按钮补 padding。
- 状态变化至少改变两项：颜色 + 位置 / 填充 / 描边 / 文字 / 图标，色盲用户也能分辨。
- 弹窗与浮层：焦点陷阱、Esc 关闭、关闭后焦点回到触发按钮；点击遮罩可关闭（危险确认除外）。
- 动效不得延迟内容可读：入场动画结束前，文字与操作也必须可见可用（或动画仅作用于装饰层）。

## 7. 属性与节奏纪律（改版时重点查）

- 禁止 `transition: all`；明确列出要过渡的属性：`background-color`、`border-color`、`color`、`opacity`、`transform`。
- 不动画布局属性：`width`、`height`、`top`、`left`、`margin`、`padding` 与大范围 `blur`；改用 `transform` / `opacity`（进度条用 `scaleX` 优于改 width）。
- hover 只做快速颜色 / 表面变化（90–150ms），不做卡片 `hover:scale`；按压用 `translateY(1px)` 或 `scale(.98)`，不做弹跳 / 过冲。
- 入场最多一次：主内容短 fade + 上移 4–8px + 小 stagger（38 / 70 / 100ms）；不要每张卡从不同方向飞入。
- 全屏一条缓动曲线 + 少数时长（用第 1 节 token）；不要每处自定义 `cubic-bezier`。
- 无意义的循环动画（呼吸、脉冲、漂浮、闪烁）一律删除，除非它表示真实进行中的状态；表示“进行中”的扫描条在 reduced-motion 下静止。
- 数字 tween（220–320ms ease-out）只用于真实数值变化，不用装饰性滚动假装加载完成。
- 键盘焦点立即出现：`:focus-visible` 描边用 0–90ms，不做延迟或淡入。

## 8. 加载动画规范（每页独立设计，禁止一模一样）

### 8.0 铁律：加载动画必须按页面 / 阵营单独设计
- **不同页面的加载动画不能一模一样**：主视觉、进度表达、退场方式至少 3 项不同；禁止把同一套「徽记 + 大标题 + 日志 + 横向进度条 + 上滑退场」换个颜色就复用。
- 先登记再实现：新页面加载动画在 `11-templates.md`「加载动画变体登记表」占一行（页面 / 阵营 / 主视觉 / 进度表达 / 退场方式）。
- 共同底线（可以相同）：总时长 ≈ 1.4–1.6s；真实阶段驱动，不做假加载 / 假百分比；点击任意处 / 任意键 / Esc / 跳过按钮可立即收束；reduced-motion 直接跳过；退场后才触发页面入场；`<noscript>` 隐藏遮罩；进度条 `role="progressbar"` + `aria-valuenow`；监听 `prefers-reduced-motion` 中途切换立即收束；顶栏保留「重播加载」入口。

### 8.1 罗德岛仓储控制台：PRTS 库位扫描（`assets/templates/rhodes-warehouse-console.html`）
- 主视觉：深色 PRTS 终端底 + 左侧 **6×6 库位网格（36 格）**，橙色扫描光束自上而下循环扫过；格子按 31ms/格 逐格点亮（`is-on` 橙点 + 底条），完成时全部转绿（`is-done`）。
- 右侧终端列：kicker + 大号 `WAREHOUSE 07`（condensed）+ 等宽副题 + **已校验库位计数**（`00 → 36` 橙色大数字）+ **5 级阶段梯**（终端握手 / 权限校验 / 库位扫描 / 冷链回路 / 库存对账，STANDBY → SCANNING → OK）+ **18 段 LED 进度格**（橙 → 完成转绿）+ 阶段名 + 跳过提示 + 跳过按钮。
- 退场：**水平快门收束**——`clip-path: inset(0 → 49.6% 0 49.6% 0)` + 淡出 380ms，与莱茵的上滑退场明显不同。
- 时长约 1.48s + 460ms 退场；顶栏「重播加载」调用 `startBoot()`；reduced-motion 下 CSS 隐藏 `.boot`、JS 直接 `finishBoot(true)`。

### 8.2 莱茵生命官网首页：ANALYSIS OS 接入序列（`assets/templates/rhine-lab-narrative.html`）
- 主视觉：暖象牙白全屏底 + 圆环/∞ 线稿徽记（环旋转、橙色弧段）+ `ANALYSIS OS v4.2` kicker + 大号 `RHINE LAB` + 逐行日志（`boot-log`）+ 横向刻度进度条 + 百分比。
- 退场：整体 `translateY(-101%)` 上滑 420ms。
- 与罗德岛仓储的差异：浅色 vs 深色、徽记 vs 库位网格、日志 + 百分比条 vs 阶段梯 + LED 格、上滑 vs 快门收束。

### 8.3 后续新增页面的变体方向（任选其一并登记，不得复用已登记组合）
- 货架 / 托盘逐层落位；雷达扇面扫描 + 回波点；打印 / 盖章式（纸张推进 + 印章落定）；命令行逐字敲入 + 光标；线路图式阶段推进；声呐 / 波形填充；翻牌数字；机械臂抓取入库等。要求：主视觉 1 个、进度表达 1 种、退场 1 种，三者都不同于已登记页面。

### 8.4 罗德岛仓储页面动效清单
- **数字滚动**：仅 KPI 真实数值，320ms ease-out；`.num-anim` 加 `aria-hidden="true"`，另给 `.sr-only` 静态终值；480ms 兜底直接写终值（防 rAF 被节流）。
- **图表入场**：柱子 `scaleY(0→1)` 420ms，错峰 38ms/列（`--i`），今日柱数值 320ms 后淡入。
- **玻璃面板扫描**：仅 `.panel--glass` 每 7s 一条极淡绿色扫描光带（`z-index:-1`，不挡内容），`ambient-off` 与 reduced-motion 关闭。
- **状态呼吸**：在线点 `.st-dot` 2.4s 呼吸、异常信标与选中定位环保留；无其他无意义循环。
- **按压反馈**：`.cmd-btn / .iconbtn / .amb-btn / .view-btn / .chip` 按压 `translateY(1px)`。
- **reduced-motion**：CSS 直接隐藏 `.boot`；JS 跳过加载与 count-up 直接呈现终值；监听 `prefers-reduced-motion` 变化，中途切换立即收束并移除入场类。
- **重播入口**：顶栏「重播加载」调用 `startBoot()`，用于演示与回归测试；无 JS 时 `<noscript>` 隐藏遮罩避免锁死页面。

## 11. 切换状态动效（分段控件 / 视图 / 库区 / 选中）
- **点击切换圆形扩散揭开（莱茵生命部门/服务/设施）**：`revealFrom(els, origin)` 在 `innerHTML` 重绘后给被切换面板加 `.rl-circle-in`：以被点击磁贴中心为圆心，先 `clamp` 到面板边界内（取离按钮最近的边缘点，避免圆心在屏外导致大半程空转），计算到最远角的 px 半径写入 `--rv-x/--rv-y/--rv-r`，`--rv-d = 500ms`，`rlCircleIn` 用 mech `cubic-bezier(.7,0,.2,1)` 做 `clip-path: circle(0 → r)`；`animationend` 后移除类，避免 `clip-path` 一直裁掉面板硬阴影。`prefers-reduced-motion` 直接跳过；重复点击同一项不重播。
- **分段切换控件（如「立体 / 平面」）**：不直接切换按钮底色，而是用绝对定位的橙色滑块 `.view-thumb` 在按钮下方 `translateX(0 → 100%)` 滑动，220ms `--ak-ease-snap`；按钮文字色 150ms 过渡；切换时滑块叠加一次 280ms 高光扫过（`.is-switching .view-thumb::after`）。按钮等宽（`flex:1 1 0`）保证滑块与选项对齐。
- **视图切换（立体 ↔ 平面）**：容器隐藏切换后给入场方加 `.is-view-in`（240ms `--ak-ease-out`，淡入 + 上移 4px），320ms 后移除类；切库区同样重放一次，避免每次重绘都重播。
- **3D 选中反馈**：选中库位时 `.iso-svg.is-sel-anim` 仅对当前选中堆垛做 240ms 亮度闪入、定位标记 240ms 下落淡入，300ms 后移除类（拖动重绘不会重播）。
- **详情条文字**：`#slotDetail` 切换内容时 180ms 淡入左移 4px（`.is-swap`）。
- **其他开关**：氛围按钮补 `color` / 圆点 `background-color` 150ms 过渡；分区按钮保留 150ms 底色 / 左边框过渡并加按压 `translateY(1px)`。
- reduced-motion 下上述过渡与扫光全部停用，滑块直接到位。

## 9. 滚动驱动 3D 叙事页（莱茵生命官网首页示范）
- **结构**：每章 `section.chapter`（高约 165vh）内含 `position: sticky; top: 0; height: 100vh` 的 `.ch-stage`；主卡 `.ch-copy` 与辅助卡 `.aux` 绝对定位，3D 画布 `position: fixed` 在底层；JS 以滚动浮点 `cf`（0–5）驱动相机关键帧插值与章节组显隐（只显示 `Math.round(cf)` 对应场景，避免过渡时两组重叠）。
- **滚轮限位**：计算各章中心滚动位置 + 页脚底部的 `stops[]`；`wheel` 监听（`passive:false`、`preventDefault()`）累计滚动量，达阈值触发 `stepBy(dir)` 平滑滚到相邻停靠点，820ms 锁防止一次手势跨多章；键盘 ↑/↓、PageUp/PageDown、空格同样按停靠点步进；弹窗打开时不拦截；点击导航 / 拖动滚动条仍可直接跳转。
- **卡片位置**：主卡 `top:50%` + `translateY(-50%)` 垂直居中，`max-height: calc(100vh - 140px)` + 卡片内滚动，避免内容变多后顶部被裁切；**`html`/`body` 用 `overflow-x: clip`，不要用 `overflow-x: hidden`**（hidden 会让 body 成为滚动容器，导致 `position: sticky` 失效、卡片随章节顶部滚出屏幕）。
- **标题换行**：`h1/h2` 用 `text-wrap: balance`，中文长标题在语义处显式 `<br>`，避免单字孤行。
- **降级**：无 WebGL 显示 `.gl-fallback` CSS/SVG 场景；`prefers-reduced-motion` 跳过开场、停 3D 循环、章节内容强制 `--vis:1`；`<noscript>` 强制显示所有卡片。
- **验证**：无头浏览器用 `--enable-unsafe-swiftshader --use-angle=swiftshader` 渲染 WebGL；截图验证 3D 时让首帧即目标章节（避免 headless 只截首帧）；用 `data-probe` 回读 `fitAll`（每章主卡 / 辅助卡都在视口内）、`--vis`、导航激活态与无报错。

## 10. 可拖动卡片（自由拖动 + 视口钳制）
- 适用：主信息卡 `.ch-copy`、辅助浮卡 `.aux` 整卡可拖动。
- 实现：`pointerdown` 忽略 `touch`（保留页面滚动）与卡片内 `button/a/input/select/textarea/label`（不挡点击）；记录起始 `--dx/--dy`，`pointermove` 更新自定义属性；CSS `transform` 合并 `var(--dx) / var(--dy)` 与原有居中 / 淡入位移；拖动时加 `.is-dragging`（`cursor:grabbing`、提升 `z-index`、关闭模糊、加深阴影）。
- 钳制：用 `getBoundingClientRect()` 减去当前偏移还原「自然位置」，把偏移限制在视口内（四周留 8px），防止拖出屏幕。
- 复位：双击卡片（非控件处）将 `--dx/--dy` 归零，并移除 `--ry` 回到默认 3D 角度。
- **3D 旋转**：左侧卡片默认 `rotateY(+15deg)`（向右转）、右侧卡片默认 `rotateY(-15deg)`（向左转），朝向画面中心，`perspective(1700px)`；窄屏居中卡片降为 -8°；视口钳制留 26px 余量抵消 3D 投影放大。
- **翻页节奏**：自研 `scrollToY` 500ms easeInOutCubic + 滚轮锁 620ms；不做全屏扫描擦除、不做相机推拉变焦（用户反馈丑且属于 3D 特效，已移除）。页面滚动特效改为：
  - 顶部 2px 橙色进度发丝线（`#scrollProg`，`scaleX(prog)`）；
  - 每章写入 `--lp`（0–1 章节内进度）：主卡按所在侧向同侧滑出/转入（`--sx = side×(1-vis)×54px`、`--sry = -side×(1-vis)×10deg`），辅助卡反向视差（`--sx = side×(1-vis)×36px`、`--sry = -side×(1-vis)×12deg`、`--py = (lp-.5)×18px`），背景巨型描边字上下漂移 −110px 并缩放 1.05→0.95，左侧竖排英文漂移 56px；
  - 章节激活时：主卡 `rlCardIn` 900ms（从所在侧 +46px、rotateY ±9°、scale .93、blur 10px 进入），辅助卡 `rlAuxIn` 860ms（延迟 140ms，从角落 +34px、rotateY ±9°、scale .9）；卡片子元素 `rlStagger` 620ms 分段 75ms 依次出现（translateX ±16px + translateY 24px + rotateY ±5° + rotateX 5° + blur 6px），辅助卡子元素延迟 290ms 起每 65ms；`is-stagger` 2250ms 后移除。
  - **乱码后落定（数字）**：`scrambleEl` 统一 600ms **线性**、自左向右 `locked = floor(t × len)` 逐位锁定；数字随机 0–9、字母随机同大小写、其余字符保持，跳码期间染橙 `is-scramble` 并写 `aria-label=终值`，结束移除；多个读数错开 `min(40, 180/(n-1))` ms（≤40ms），首屏 `.num-anim` 在 boot 隐藏后立即开始（先同步写入随机码避免闪终值），`min-width=字符数 ch` + `tabular-nums` 防抖，rAF 被节流时 setTimeout 兜底写终值；reduced-motion 直接写终值。
  - **按钮回应（黄色擦入 / 亮边扫过 / 按下）**：`.btn::before` 斜切色带（`skewX(-14deg)`、前端 22px 半透明墨晕、左右各出血）**280ms mech** `cubic-bezier(.7,0,.2,1)` 从左扫入（移出同曲线收回）；`.btn::after` 3px 亮边在悬停时 `rlEdge` **300ms mech** 自左扫到右；`:active` 下沉 `translateY(1px) scale(.985)` **100ms**；文字色 120ms、悬停延迟 80ms；`--mk / --mk-fg` 适配 primary/dark/subscribe，`[disabled]` 不生效。订阅成功时给按钮加 `.is-done`，`rlDone` **600ms mech** 笔迹穿过一次。
  - **大标题重点词马克笔阅读高亮**：`.ch-copy h1/h2 em` 改为墨色文字 + `::before` 橙色高亮笔迹（`skewX(-9deg)`、右端 16px 墨晕、上下左右出血 `.08–.12em`、`z-index:-1` 置于文字下）；章节激活（`.is-stagger`）时 `rlMarkRead` **420ms mech，延迟 420ms** 自左向右 `scaleX(0→1)` 扫过，像有人边读边划重点；静止与 reduced-motion 下直接显示完整笔迹。
  - **列表行回应**：`.news-mini li` / `.spec` 悬停时左侧 3px 橙色条 `scaleY(0→1)` **200ms snap**，整行内容右移 6px **250ms snap**（`--rl-snap = cubic-bezier(.16,1,.3,1)`）。
  - **页签伸开**：`.chip` 悬停上移 2px **400ms mech**（颜色 180ms）。
  - **逐行亮起**：章节激活时 `.news-mini li` / `.job-row` 以 `rlCome` **320ms snap**、每行晚 **38ms**（`--i`，起始 420ms）自左擦入（opacity + translateX(-14px) + clip-path）。
  - **提示擦入（出错）**：`.err` / `.sub-msg` 改为带橙色「注意」旗的墨线提示条，出现时 `rlWipeIn` **280ms mech** 自左擦入，不抖动、不变红（无效输入边框用橙色）。
  - **提示条（toast）**：`rlWipeIn` **280ms mech** 从左擦入 → 停 **2000ms** → `rlWipeOut` **160ms mech** 向右擦掉，JS 在退场结束后才移除类；`visibility` 控制隐藏，入场动画不填充以保留阴影。
  - **对话框（modal）**：打开加 `.is-opening` → 遮罩 `rlFadeIn` 200ms + `.modal` `rlPower` **280ms mech**（自上而下 clip-path 展开，结束后移除类恢复阴影）；关闭加 `.is-closing` → `.modal` `rlShut` **180ms mech** 自下而上收合 + 遮罩 `rlFadeOut` 160ms，**190ms 后**才 `hidden` 并归还焦点；reduced-motion 立即开关。
- **必须临时关闭原生平滑滚动**：若 `html{scroll-behavior:smooth}`，逐帧 `window.scrollTo` 会被浏览器再次平滑化，表现为「延迟后直接跳到下一页、过渡动画看不到」。`scrollToY` 开始时暂存并把 `document.documentElement.style.scrollBehavior` 设为 `auto`，动画结束（`p>=1`）再恢复；`DUR=500`（滚轮锁 620ms）。
- **分区拖动**：卡片中间拖动 = 平移位置；左右边缘拖动 = 绕 Y 轴左右旋转（`--ry = 起始角 + Δx × 0.35°`，±82°）；上下边缘拖动 = 绕 X 轴俯仰（`--rx = 起始角 + Δy × 0.3°`，±42°）；边缘带为 24%，光标随区域切换 `ew-resize / ns-resize`，双击复位位置与角度。
- 提示：卡片右下 / 左下角低对比 `⠿ DRAG` 小标（hover 变清晰）；**卡片必须 `transition: none`**（至少不迁移 transform），否则拖动滞后 / 自定义属性更新被过渡延迟。
- reduced-motion 下拖动仍可用（属于直接操纵，不是装饰动画）。

## 12. 可复用动效套件（`assets/motion.css` + `assets/motion.js`）

莱茵生命叙事页沉淀的「回应操作 / 进出与状态变化」动效已抽成**与阵营无关的通用套件**：引用 `assets/tokens.css`（含 `--ak-ease-mech: cubic-bezier(.7,0,.2,1)`、`--ak-ease-soft` 及 `--ak-dur-*` 节拍 token）+ `assets/motion.css` + `assets/motion.js`（暴露 `window.AKMotion`）即可在任意页面复用；`rhine-lab-narrative.html` 内的同名效果即此套件的页面级实现。全部效果在 `prefers-reduced-motion` 下瞬时到位、延迟归零。

| 效果 | CSS 类 / Keyframes | JS API | 节拍 |
|---|---|---|---|
| 马克笔按钮（擦入 + 亮边扫过 + 按下 + 完成穿过） | `.ak-mk-btn`（`--primary` / `--dark` 变体，`--mk / --mk-fg` 可改笔色与字色）`akEdge / akDone`；`.is-done` | 完成后给按钮加 `.is-done` 620ms 后移除 | 擦入 280ms mech；亮边 300ms mech；按下 100ms（下沉 1px、缩 .985）；完成 600ms mech |
| 大标题马克笔阅读高亮 | `.ak-mk`（`<em class="ak-mk">重点词</em>`），紧行距大标题加 `.ak-mk--tight`；`akMarkRead`；`.is-reading` 触发 | `AKMotion.markReading(root, '.ak-mk')` | 延迟 420ms + 420ms mech 自左向右 `scaleX(0→1)` |
| 乱码后落定 | `.ak-scramble`（跳码时 `.is-scramble` 染强调色） | `AKMotion.scramble(el, '42')` / `AKMotion.scrambleAll(root, { selector: '.metrics i' })`（读 `data-final`，多个错开 ≤40ms，先写随机码防闪终值，`aria-label` 存终值，rAF 兜底） | 600ms 线性、逐位 `floor(t×len)` 锁定；数字/字母跳码，其余保持 |
| 点击切换圆形扩散揭开 | `.ak-reveal-in` + `akCircleIn`（`--rv-x/--rv-y/--rv-r/--rv-d`） | `AKMotion.reveal([el], { x: e.clientX, y: e.clientY })`（圆心收拢到内容块内最近边缘点） | 500ms mech，`clip-path: circle(0→r)`；结束移除类恢复阴影 |
| 提示条 toast | `.ak-toast` + `.is-show` / `.is-closing`；`akWipeIn / akWipeOut` | `AKMotion.toast(el, { hold: 2000 })` | 左擦入 280ms mech → 停 2000ms → 右擦出 160ms mech |
| 对话框 modal | `.ak-dialog-scrim`（`.is-opening / .is-closing`）+ `.ak-dialog`；`akFadeIn/Out`、`akPower/akShut` | `AKMotion.openDialog(scrim)` / `AKMotion.closeDialog(scrim, done)`（190ms 后才 `hidden`） | 通电 280ms mech；关上 180ms mech；遮罩 200 / 160ms |
| 出错提示擦入 | `.ak-notice`（自带橙色「注意」旗；`hidden` 切换出现） | 切换 `hidden` 即可（重复出现可先 `hidden=true` 再 `false` 重播） | 280ms mech 左擦入；不抖动、不变红（无效输入边框用强调色） |
| 列表行回应 | `.ak-rows`（行悬停左侧 3px 色条 + 内容右移） | — | 色条 200ms snap；右移 6px 250ms snap |
| 列表逐行亮起 | `.ak-rows.is-stagger > *`（行上写 `style="--i:n"`）；`akCome` | 切换列表内容后给容器加 `.is-stagger`，动画结束后移除 | 320ms snap，每行晚 38ms，自左擦入 |
| 页签伸开 | `.ak-tab-expand` | — | 悬停上移 2px，400ms mech（颜色 180ms） |

```html
<link rel="stylesheet" href="assets/tokens.css">
<link rel="stylesheet" href="assets/motion.css">
<script src="assets/motion.js"></script>
<button class="ak-mk-btn">提交访问</button>
<h2>重塑<em class="ak-mk ak-mk--tight">生命</em>边界</h2>
<span class="ak-scramble" data-final="37">37</span>
<div class="ak-toast" id="toast">已保存</div>
<div class="ak-dialog-scrim" id="dlg" hidden><div class="ak-dialog">…</div></div>
<script>
  AKMotion.scrambleAll(document);
  AKMotion.toast(document.getElementById('toast'));
  document.querySelector('.ak-mk-btn').addEventListener('click', function () {
    AKMotion.openDialog(document.getElementById('dlg'));
  });
</script>
```

约定：`.ak-reveal-in` / `.is-stagger` / `.is-opening` 等「一次性类」用完必须移除（CSS 动画的 `clip-path` 终态若常驻会裁掉硬阴影）；套件不绑定任何阵营色，强调色取 `--ak-accent`，需换色时覆盖 `--mk / --mk-fg` 或强调色 token。
