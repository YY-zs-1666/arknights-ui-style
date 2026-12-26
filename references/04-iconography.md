# 04 · 图标与图形语言

> 图标规范全部以几何母题 + 线框语言描述，**产出中不得贴游戏原图，必须用 SVG/CSS 重画。**

## 1. 几何母题表

| 母题 | 典型图标 | 语义 | 画法 |
|---|---|---|---|
| 六边形 | 至纯源石、参数凭证、关卡评价、回收站、货箱 | 矿物、模块、可组合单元、存储 | 平顶六边形，1.5–2px 描边或切面填充；可内嵌数字/徽章 |
| 菱形 / 切角票证 | 合成玉、寻访货币、五色凭证 | 晶体、票据、抽取与兑换资格 | 45° 旋转方形，内嵌小菱形；切角矩形票证 |
| 三角 / 箭头 | 开始行动、汐斯塔徽、机动机制符 | 方向、行动、位移、进攻 | 实心等边三角或 2px 折线箭头 |
| 等距方块 | 编队插槽、基建楼块、制造立方体 | 生产、编组、空间、基地 | 30° 等距投影，顶面亮/侧面暗双色块，半透明叠层 |
| 对称纹章 | 六国势力徽、精英化交叉徽、企鹅物流 | 阵营、身份、荣誉、组织 | 中轴对称剪影，单色或低饱和金属色 |
| 圆环与刻度 | 技能充能点、倍速循环、理智脑、瞄准放大镜 | 进度、能量、侦查、战术操作 | 2px 圆环 + 缺口/刻度，十字准星 |
| 电路/迷宫线 | 理智纹样、卡片暗纹、终端背景 | 数据、终端、科技路径 | 等宽折线（8px 网格），低对比度叠在底纹上 |
| 节点连线 | 时间线、关卡路径、主页图标 | 网络、连接、路径 | 六边形/圆点节点 + 细折线，2px |

## 2. 图标画法规范

- **网格**：24×24 画板，主轮廓落在 2px 安全边距内；笔画 1.5–2px，端点方切（`stroke-linecap: square`），拐角尖角。
- **填色**：线性图标用 `currentColor`；实心图标用单色剪影 + 至多 1 个高光面。
- **底板**：深色半透明方块（`rgba(29,30,32,.72)`，直角，32–40px）或圆形道具底板（稀有度外圈）；浅色页面上改用白色/浅灰底板 + 深色线条。
- **选中态**：底板/图标变 `--ak-accent`，或加 2px 青蓝外框。
- **禁止**：圆头粗线条、卡通圆角、多色渐变、拟物高光堆叠、emoji 替代图标。
- 图标必须配文字标签（中文 + 可选英文微标签）；不要只放图标。

## 3. 色彩编码（形状 + 颜色 + 数字三重冗余）

| 类别 | 形状 | 颜色 | 说明 |
|---|---|---|---|
| 龙门币 | 中文艺术字标（蓝白） | 蓝 `#5273DF` | 顶栏与商店复用同一轮廓 |
| 合成玉 | 红色菱形晶体 + 内部小方块 | 红 `#B3372E` | 稀有货币 |
| 至纯源石 | 金色六边形等距晶体 | 金 `#D8B443` | 最高价值货币 |
| 加号按钮 | 圆形深底 + 白色十字 | 白 | 永远贴在货币数字右侧 |
| 凭证 | 切角票证/徽章，共享外轮廓 | 绿/金/蓝/红/紫 五色 | 色相区分兑换渠道 |
| 道具 | 圆形底板 + 拟物小插画 | 外圈稀有度：灰/绿/蓝/紫/金/橙 | 1–6 星 |
| 通知角标 | 六边形或 pill + 白数字 | 红=紧急、橙=任务、绿=可收取 | 贴右上角 |
| 理智 | 脑形/迷宫线 + 超大数字 | 金/白 | `185 理智/205` |
| 技能 | 方形深底 + 高饱和主图形 + 横向光带 | 蓝/红按类型 | 上方 3 枚充能白点 |

## 4. 15 类图标与数量（来自图标库）

| 分类 | 数量 | 代表内容 |
|---|---|---|
| 01 顶部状态栏与货币 | 9 | 合成玉、至纯源石、龙门币、设置、邮件、日历、等级环 |
| 02 主界面功能入口 | 25 | 终端/编队/干员/采购/招募/任务/基建/仓库导航卡与装饰图形、角标 |
| 03 通用导航与按钮 | 10 | 返回、主页、勾选、翻页箭头、删除、快捷编队、开始行动三角 |
| 04 邮件社交 | 6 | 企鹅物流徽记、邮件附件、信封 |
| 05 设置与用户中心 | 6 | 手柄、喇叭、对话气泡、人形、登出、齿轮 |
| 06 公开招募与寻访 | 11 | 招募加号槽、联络次数、寻访货币、六星、寻访按钮 |
| 07 商店与凭证 | 20 | 五色凭证、商店分区、养成材料 |
| 08 仓库道具 | 36 | 源石、凭证、招聘许可、作战记录、材料、仓库页签 |
| 09 任务系统 | 19 | 日常/周常页签、奖励圆、进度棋子 |
| 10 关卡与战斗 HUD | 14 | 理智、关卡评价、放大镜、倍速、代理指挥、演习、开始行动 |
| 11 阵营与势力徽标 | 8 | 哥伦比亚、米诺斯、萨尔贡、汐斯塔、维多利亚、伊比利亚等 |
| 12 基建与设施 | 10 | 贸易/制造/发电/回收站、移动人形、警告与通知角标 |
| 13 干员技能与精英标识 | 10 | 技能方块、充能点、精英化交叉徽、统一角标 |
| 14 训练与情报 | 8 | 攻速、异常、推拉、元素损伤等线性图标 |
| 15 玩法与关卡入口 | 8 | 资源关卡机制符、底部模式导航几何图标 |

## 5. 自绘 SVG 模板（可直接改用）

```html
<!-- 六边形徽记 -->
<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">
  <polygon points="12,1 22,6.5 22,17.5 12,23 2,17.5 2,6.5"
           fill="none" stroke="currentColor" stroke-width="2"/>
</svg>

<!-- 菱形合成玉 -->
<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">
  <path d="M12 2 L22 12 L12 22 L2 12 Z" fill="none" stroke="currentColor" stroke-width="2"/>
  <path d="M12 8 L16 12 L12 16 L8 12 Z" fill="currentColor"/>
</svg>

<!-- 等距立方体 -->
<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">
  <path d="M12 2 L21 7 L21 17 L12 22 L3 17 L3 7 Z" fill="none" stroke="currentColor" stroke-width="1.5"/>
  <path d="M3 7 L12 12 L21 7 M12 12 L12 22" fill="none" stroke="currentColor" stroke-width="1.5"/>
</svg>
```

## 6. 内置常用图标集（48 枚）

位置：`assets/icons/`（独立 SVG × 48 + `sprite.svg` + `icons.css` + `preview.html`），生成脚本 `scripts/build_icons.py`。

- **规格**：24×24 viewBox，`stroke-width: 2`，`square` 端帽 + `miter` 转角，`fill="none"`，`currentColor`；少量实心部分（圆点、播放三角、暂停条）用 `fill="currentColor" stroke="none"`。
- **覆盖**：
  - 导航：返回 `back`、前进 `forward`、首页 `home`、我的 `user`、菜单 `menu`、关闭 `close`、更多 `more`、搜索 `search`、设置 `settings`、通知 `bell`、消息 `mail`、日历 `calendar`、应用 `grid`、列表 `list`
  - 操作：新增 `plus`、减少 `minus`、完成 `check`、编辑 `edit`、删除 `delete`、下载 `download`、上传 `upload`、分享 `share`、复制 `copy`、刷新 `refresh`、筛选 `filter`、排序 `sort`、外链 `external`、全屏 `fullscreen`、退出 `logout`、扫描 `scan`、拖拽 `drag`
  - 对象与状态：收藏 `star`、查看 `eye`、锁定 `lock`、警告 `warning`、信息 `info`、帮助 `help`、时间 `clock`、定位 `location`、安全 `shield`、文件 `file`、文件夹 `folder`、数据 `chart`、开始 `play`、暂停 `pause`、标签 `tag`、图片 `image`、书签 `bookmark`
- **命名**：sprite symbol 为 `ak-icon-<name>`，独立文件为 `assets/icons/<name>.svg`。
- **用法**：

```html
<!-- 独立文件 -->
<img src="assets/icons/back.svg" width="24" height="24" alt="返回">
<!-- 内联 sprite（继承 currentColor） -->
<svg class="ak-icon" aria-hidden="true"><use href="assets/icons/sprite.svg#ak-icon-back"/></svg>
<!-- 带文字按钮 -->
<button class="ak-btn ak-btn--ghost"><svg class="ak-icon"><use href="#ak-icon-back"/></svg>返回</button>
```

- **尺寸**：`.ak-icon` 默认 1.25em；`--16 / --20 / --24 / --32`；导航 24，行内 16–18，工具条 20。
- **颜色**：默认 `currentColor`；hover / 选中用 `--ak-accent`，禁用降透明度到 0.4；深色底随 `--ak-text-inverse`。
- **状态**：常态 / hover（边框或图标转 `--ak-accent`）/ selected（`--ak-accent` 底 + `--ak-accent-contrast` 图标）/ disabled（0.4）。
- **预览**：`assets/icons/preview.html`（48 枚 × 24px 网格、16–48 尺寸、状态与导航示例、23 阵营切换、深浅切换）。
- **扩展**：在 `scripts/build_icons.py` 的 `ICONS` 里加一条 `(key, 中文, English, inner_svg)` 后重跑脚本；保持 24 网格、2px 线、直角端帽、无圆角 / 渐变 / emoji；原创重绘，不复制官方图标。
- 生成：`python scripts/build_icons.py`。

## 7. 参考文件

- `assets/icons/`：48 枚内置常用 UI 图标（SVG + sprite + 预览页）
