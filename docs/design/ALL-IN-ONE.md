# Council Chamber · 高保真界面设计 prompt（合集）

> 由 `scripts/build-design-allinone.py` 从 `00-master-brief.md` 与 8 份分屏 prompt 拼接生成，请勿手改。
> 想单独设计某一屏时，用对应的分屏文件即可；这份合集用于一次性下发全部八屏。

**给接收方的一句话说明**：下面是一套审议工具的八个界面。视觉风格参考 Instagram（配色、字体、间距、圆角、头像与图标语言、布局密度），
**功能与信息架构完全是本项目自己的，不要引入任何 Instagram 的产品概念或社交功能**。
每屏都可以单独产出一个单文件 HTML 高保真原型；也可以一次做完八屏。数据全部是真实的，不要用占位内容。

---

# 第一部分 · 总纲（设计系统）

> 这是跨屏共享的设计系统。单独设计某一屏时，把这份总纲和那一屏的 prompt 一起粘贴；
> 只做一屏时，每屏 prompt 自带了 token 摘要，也可以单独用。

---

## 一、这个产品是什么

一套审议引擎，**278 个席位**坐在同一场会议里：

- **认知透镜席 18 个**（`agents/council-*.md`）——苏格拉底、塔勒布、拉姆斯之类。他们提供**怎么想**：一套接地协议、一个显式推理方法、以及公开承认的盲区。
- **领域专家席 260 个**（`roster/specialists/`）——SRE、合规审计师、增长黑客之类。他们提供**懂什么**：某一个学科内部的实操判断。

一个透镜席能告诉你"这个方案是脆的"，但说不出 SLO 该定多少；一个领域席能算出错误预算，但看不出你正在一个肥尾领域里按平均值做优化。**让两类席位同席，就是这个产品存在的理由。**

界面要卖的东西是**分歧质量**，不是"AI 更聪明"。这句话是所有设计取舍的最终裁判。

---

## 二、视觉风格：Instagram

**Instagram 只作视觉风格参考——配色、字体、间距、圆角、头像与图标语言、布局密度。功能与信息架构完全是本项目自己的。**

这条边界是硬的，写在最前面：不要把 IG 的产品概念（story、feed、explore、profile、archive、highlights、关注流）搬进来，也不要因为"某块看起来像 IG 的某个东西"就给它加上那个东西的行为。要做的界面就是下面第五、第八节定义的那些，只是穿上 Instagram 的外观。

### 表面处理（IG 最容易辨认的特征）

- **近乎无边框。** 几乎不用卡片框、不用阴影。分隔靠**留白**与 1px 极低对比度发丝线。
- **桌面端居中定宽内容列 ~600–640px，不铺满屏宽。** 两侧留白，这是 IG 桌面端最显著的一点。
- 移动端内容边到边，横向 padding 16。
- 需要分区时，优先加大垂直留白，其次才是发丝线，最后才考虑背景色差。

### 暗色调板

IG dark 的层级关系是近纯黑逐级抬升：`#000` → `#121212` → `#1a1a1a`，边框 `#262626`，主文字 `#f5f5f5`，次文字 `#a8a8a8`，三级 `#737373`，**单一强调色小面积使用**。

仓库现有 token 本来就几乎是这套关系，所以保留 token 值，按上面的层级组织（见第三节）。强调色用 `#C5F23F`，用途严格限定在协议层元素。

### 字体

- 中性无衬线系统字栈，不用装饰性字体。
- **强字重对比**：主体名 600，正文 400，次要信息 400 + 降低不透明度。层级靠字重和明度拉开，不靠字号堆叠。
- 字号克制：正文 14 / 名字 14(600) / 次要 12 / 标题 16–18。
- 行高宽松 1.5–1.6；16px 以上收紧字距约 `-0.01em`。
- 像素字 `"Press Start 2P"` 的使用范围收窄到**只剩计数与轮次编号**（IG 的视觉语言里没有装饰性字体的位置）。中文正文绝不使用。

### 圆形与圆角

- **头像正圆；外环 2px，环与头像之间留 2px 间隙**——这个间隙是 IG 头像环的标志性细节，不要让环贴着头像。
- 按钮与 chip 全圆角 pill。
- 输入框与容器 8–12px。
- 媒体 0–4px（接近直角）。

### 图标

线性描边 1.5–2px，24×24 网格，圆头端点，outline 不填充。**仅激活态填充。** 不用彩色图标，不用双色图标。

### 间距与密度

- 8pt 基准：区块间 16/24，紧凑元素 4/8。
- 低密度、单列优先、一屏聚焦一件事。宁可让用户多滚一屏，也不要把两件事挤在一屏里。

### 动效

快而短：150–200ms `ease-out`，无弹跳，只做透明度与轻微位移。不要缩放弹跳、不要视差、不要装饰性动画。

### 红线：只借视觉，不借功能

产出里**不得出现** IG 的功能概念（story / feed / explore / profile / archive / highlights / 关注流），也**不得出现**社交产品的功能元素：点赞、粉丝数、follow 按钮、分享到社交、表情反应、热门排序、算法推荐位、无限下拉。

这不只是"我们不需要"——这个产品卖的是**保留分歧**。一个被点赞多的少数派意见依然是少数派意见；一旦界面开始给发言排人气，用户就会按受欢迎程度而不是论证强度来读，而那正是盲评首轮、匿名交叉质询、加权计票花力气去防的事。

同时**不得复刻 Instagram 的品牌身份**：logo、官方渐变 `#833AB4 → #FD1D1D → #FCAF45`、专有字体、"Instagram" 字样。借的是视觉手法，不是品牌。成品必须一眼看出是 council。

---

## 三、Design token

全部取自仓库现有文件（`viewer/react-viewer/src/styles.css` 的 `:root` 与 `assets/BRAND.md`），不要新造。

```css
:root {
  /* 结构 —— 按第二节的近纯黑层级组织：底 → 抬升一层 → 抬升两层 → 发丝线 */
  --page:    #07080a;   /* 底：页面最底层 */
  --surface:  #111319;   /* 抬升一层：内容列、面板 */
  --surface-2:#16181f;   /* 抬升两层：浮层、悬停态。极少用 */
  --line:        rgba(255,255,255,.13);   /* 发丝线，默认分隔 */
  --line-strong: rgba(255,255,255,.24);   /* 需要强调的分隔 */

  --stage:   #f4f6f8;   /* 会议室房间 —— 全局唯一亮区，仅 02-stage 使用 */

  /* 文字三级，靠明度拉开层级 */
  --ink:     #f8fafc;   /* 主 */
  --muted:   #9aa3af;   /* 次 */
  --faint:   rgba(154,163,175,.62);  /* 三级：时间戳、辅助说明 */

  --radius:      12px;  /* 容器 */
  --radius-sm:    8px;  /* 输入框、小容器 */
  --radius-pill: 999px; /* 按钮、chip、标签 */

  /* 协议强调色 —— 见下方"柠檬绿的唯一职责"，六处穷举 */
  --protocol: #C5F23F;

  /* 语义 */
  --pass:   #34d399;   /* 通过 / 越过阈值 / 实证标签 */
  --warn:   #fbbf24;   /* 警示 / 战略标签 */
  --deny:   #ef0000;   /* 否决 / A 面投票 */
  --vote-b: #31ff68;   /* B 面投票 */
}
```

`--surface-2` 要克制：IG 的暗色界面几乎是平的，层级主要靠留白和发丝线，不靠背景色差堆叠。三层以上的抬升是这套风格里的错误。

**字体**

```css
--font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC",
             "Microsoft YaHei", "Noto Sans CJK SC", sans-serif;
--font-mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
```

- 全站正文与标题都用 `--font-sans`，层级靠字重（600 / 400）与明度，不靠换字体。
- `--font-mono` 只用于技术标识：`engineering-sre`、`error-budget-accounting`、`STANCE`。
- 像素字 `"Press Start 2P"` 只保留在**计数与轮次编号**（如 `3 / 8`、`第 1 轮`）。中文正文绝不使用；标题也不再使用——IG 的视觉语言里没有装饰性字体的位置。

### 柠檬绿的唯一职责

`#C5F23F` 是 council 的品牌色，在现有 viewer 里**一次都没出现过**。这次引入，但只承担一件事：**标记协议层元素**。

允许用柠檬绿的地方，穷举：

1. 证据标签 chip 的选中态
2. 共识阈值线（加权计票条上那根刻线）
3. 认知透镜席的状态环
4. 领域权重席 1.5× 徽章
5. outcome ledger 的状态点
6. 品牌标记 / favicon

**不允许**把它当通用强调色、不允许做主按钮底色、不允许做大面积填充。

这样两套视觉语言就此合一：**暗壳 = 分析仪器（council），亮台 = 会议现场（meeting room），柠檬绿 = 把两者缝起来的协议线。**

---

## 四、席位状态环编码

环是这套界面的主力状态载体。全部状态必须**在静止截图里可分辨**，不能只靠动效区分（截图、无障碍、`prefers-reduced-motion` 都要求这一点）。

| 状态 | 环 | 说明 |
| :--- | :--- | :--- |
| 认知透镜席 | 2px 实线 `--protocol`，与头像留 2px 间隙 | 与领域席一眼可分 |
| 领域专家席 | 1.5px 实线 `--line-strong`，同样留 2px 间隙 | 默认 |
| 领域权重席 1.5× | 双环 + 角标徽章 | 组盘时锁定，之后不可改 |
| 正在发言 | 环加粗 + 缓慢呼吸 | 同时头像微放大 |
| 正在思考 | 虚线环 + 缓慢旋转 | 对应 `chamber.py thinking` 打开的生成窗口 |
| 氛围席（可发言） | 环 40% 透明 | `nod` / `reserve` / `thinking` |
| 氛围席（不发言） | 环 20% 透明 + 灰度头像 | `phone` / `zzz` |
| 匿名轮 | 环变虚 + 头像替换为遮罩块 | **必须遮住真实身份** |

---

## 五、三条不可协商的设计判断

这三条来自协议本身，不是视觉偏好。违反任何一条，界面就在骗人。

### 1. 未解决优先于推荐

裁决书的信息层级必须让**"这个议会不知道什么"排在"它建议做什么"之上**。这是 `SKILL.md` STEP 7 的明确要求。

常见的产品直觉是把结论卡片置顶——**这里要反过来**。一个把未解决问题折叠进"更多"的裁决书，会让用户以为议会比实际更有把握。

### 2. 阈值线必须画出来

加权计票如果只画百分比条，就退化成了普通投票。条形之外**必须有一根 2/3 阈值刻线**，并且越线与未越线要有**不同的静止态**（颜色 + 形状，不是靠动画）。

理由：这条线是整套融合里技术收益最大的一处。原来的陪审团流程是"循环到全票统一"——无界的，一个真实异议者就让它永不结束。换成阈值之后，会议才有了诚实的终止条件。看不见这条线，用户就理解不了"为什么这轮停了"或"为什么这轮没停"。

### 3. 匿名轮必须真的匿名

交叉质询轮在 transcript、席位环、任何 tooltip 或 hover 里都**只能显示 `Member B` / `Member C`**，头像用遮罩态。

理由：这一轮的全部意义就是让席位按论证质量而不是身份来判断（Choi et al., arXiv:2510.07517）。UI 泄露真名，这一轮的协议就白跑了。**这是正确性问题，不是隐私偏好。**

---

## 六、可复用的仓库资产

**不要重画这些东西**，直接引用：

| 路径 | 内容 |
| :--- | :--- |
| `viewer/art/meeting-room-base-v1.png` | 空会议室底图（竖长桌，高位斜俯视） |
| `viewer/art/layers/*.svg` | `room-empty` / `table-long-vertical` / `chair-{host,left,right}-{back,front}` / `table-occluder-{left,right,bottom}` |
| `viewer/art/sprites/cow-*.svg` | 5 种体型 × 坐姿；动作 `talk` / `nod` / `challenge` / `think`；4 帧行走 |
| `viewer/art/asset-manifest-v1.1.0.json` | **11 个锚点**（1 主持 + 左右各 5）、百分比坐标、`depth` 值、层序规则 |
| `viewer/art/model-action-manifest-v1.2.0.json` | 体型策略：只有颜色、小配件、外部标签可以随人格变，**不给每个人格新建体型** |
| `viewer/react-viewer/src/react-bits/` | BorderGlow / DecryptedText / DotGrid / GlassSurface / LetterGlitch / Radar / TextType |
| `assets/logo-mark.svg` | 环形席位标记（中心节点 + 6 卫星 + 辐条），可做 favicon 与空态图形 |

### 舞台层序（来自 asset-manifest）

```
room-background (z=0)
  → entry-door (z=8)
    → chair-back (z = anchor.depth − 2)
      → cow-agent (z = anchor.depth)
        → chair-front (z = anchor.depth + 2)
          → table-occluder
            → speaker card
```

规则：**y 越大、椅子行越靠下的，画得越靠上**。锚点用百分比，舞台宽高比 3:2。

---

## 七、栅格、间距、动效、无障碍

- **布局**：桌面端居中定宽内容列 600–640px，两侧留白；需要辅助信息时用左侧固定导航栏（图标 + 文字）或右侧 320 辅助列，但**内容列本身不加宽**。移动端单栏，横向 padding 16。
- **间距**：8pt 基准。区块间 16/24，紧凑元素 4/8，大分区 32/40。分隔优先用留白，其次发丝线。
- **圆角**：容器 12px、输入框 8px、按钮与 chip 全圆角 pill、媒体 0–4px。头像与状态环正圆，环与头像留 2px 间隙。
- **动效**：150–200ms `ease-out`，无弹跳。必须实现 `prefers-reduced-motion: reduce`——关掉呼吸、旋转、打字机，**保留所有静止态编码**。
- **对比度**：正文对底色 ≥ 4.5:1，大字与图形边界 ≥ 3:1。`--muted #9aa3af` 对 `--surface #111319` 合格；`--faint` 只用于非必要信息，不承载语义。
- **不靠颜色单独承载信息**：投票 A/B、越线/未越线、透镜/领域，都必须同时有形状或文字区分。
- **键盘可达**：席位条、筛选器、投票条、时间轴全部可 Tab，焦点环用 `--protocol` 且 2px 可见。

---

## 八、通用硬约束

产出必须满足：

1. **单文件 HTML**，内联全部 CSS/JS，不引用任何外部 CDN、字体、图片主机。图片用 data URI 或纯 CSS/SVG 绘制。
2. **深色为默认**，`--stage` 是唯一亮区。同时实现浅色模式（`prefers-color-scheme` + `:root[data-theme]` 双向覆盖）。
3. **响应式**：宽内容（278 席表格、长 transcript、投票历史）在自己的 `overflow-x: auto` 容器里滚，页面本体永不横向滚动。
4. **真实数据**：用 `fixtures.md` 里的席位、发言、票数。**不要 lorem ipsum，不要编造席位名。**
5. **中文界面文案**，技术标识（`engineering-sre`、`error-budget-accounting`、`STANCE`）保持英文原样。
6. **只借视觉不借功能**：不得出现第二节红线列出的 IG 功能概念、社交功能元素或 Instagram 品牌身份。
7. **表面保持平**：不用卡片框与阴影，分隔靠留白与发丝线；桌面端内容列居中定宽，不铺满屏宽。

---

## 九、验收（通用）

每屏 prompt 有自己的验收清单，以下几条对所有屏生效：

- [ ] 静止截图里能分辨全部席位状态，不依赖任何动画
- [ ] 关掉动效（`prefers-reduced-motion`）后，没有任何信息丢失
- [ ] 页面本体不横向滚动，浏览器缩到 375px 宽仍可用
- [ ] 柠檬绿只出现在第三节穷举的六处
- [ ] 表面是平的：没有卡片框、没有阴影，分隔靠留白与发丝线
- [ ] 桌面端内容列居中定宽（~600–640px），没有铺满屏宽
- [ ] 头像是正圆，环与头像之间有 2px 间隙
- [ ] 全篇没有点赞、粉丝、follow、热门排序，也没有 story / feed / profile 这类 IG 功能概念
- [ ] 数据全部来自 `fixtures.md`，无编造


---

# 第二部分 · 八屏

以下每一节都是一屏的完整需求，可独立执行。

---

# 01 · 组盘（Convene）

你是一名资深产品设计师兼前端工程师。请为 **Council Chamber** 设计并实现「组盘」界面的高保真原型。

产出一个**单文件 HTML**（内联全部 CSS/JS，不引用任何外部资源），我会直接在浏览器里打开评审。

## 这一屏在回答什么

用户有一个难决定，需要从 **278 个席位**里挑出一桌人。这一屏要替他回答：**这一桌人，能不能真的产生分歧？**

不是"选人"这么简单。协议对一个合法的 panel 有硬性要求，界面必须让这些要求**在提交之前就可见**，而不是提交之后报错。

## 产品背景（读完再动手）

席位分两类：

- **认知透镜席 18 个**：提供*怎么想*。苏格拉底、塔勒布、拉姆斯之类，每个有显式推理方法和公开承认的盲区。
- **领域专家席 260 个**：提供*懂什么*。SRE、合规审计师、增长黑客之类，某学科内部的实操判断。

两类同席就是这个产品的意义：透镜席能说"这方案是脆的"但定不出 SLO；领域席能算错误预算但看不出你在肥尾领域按平均值优化。

三条协议约束，全部要在这一屏体现：

1. **方法唯一性（panel-local）**：同一场会议里，两个席位不能共用同一个 `reasoningMethod`。这是 panel 内约束，不是全局唯一——278 席不可能各想各的。碰撞时要提示替换（优先同 division 或同 tensionAxis），实在没有就宁可少一席也不要方法重复。
2. **领域权重席（1.5×）**：领域最贴题的那一席拿 1.5 倍计票权重。**必须在任何分析开始之前锁定**——看到票再选权重席就等于让人事后调结果。两席同等贴题时选"无"，不要硬挑。
3. **极性对分离**：一对互为对手的席位不能路由到同一个 provider，否则同一个模型家族同时扮演正反两方。

## 必须可见的信息（按优先级）

1. **当前 panel 的合法性**——方法有没有碰撞、权重席锁没锁、有没有极性对同 provider。这是这一屏的主角，不是角落里的小徽章。
2. **已选席位条**——横向头像环，透镜席与领域席一眼可分。
3. **搜索与筛选**——278 席不可能靠翻。按 division（14 个）、tensionAxis（8 条）、reasoningMethod（47 种）筛。
4. **每席的判断依据**——`polarity` 那句话（比如"Reliability is a budget, not a wish"）比职位名更能帮人决定要不要请他。
5. **provider 路由预览**——哪席跑哪个模型、哪对被分开了。
6. 模式选择：`council`（3 透镜 + 0~2 领域）/ `chamber`（2 透镜 + 6~8 领域 + 氛围席补到 10）/ `jury`（chamber + 投票流程）。

## 视觉风格要点

- **席位行不用卡片框。** 头像 + 名字 + `polarity` 一句话排成一行，行与行之间靠留白与 1px 发丝线分隔。整页几乎看不到方框。
- **头像正圆，外环 2px 且与头像留 2px 间隙。** 透镜席用 `--protocol` 实环，领域席用 `--line-strong` 细环，权重席加双环与角标。
- **筛选器是横向滚动的 pill chip**，吸顶，选中态填充、未选中态描边。不要下拉菜单堆叠。
- **合法性提示是整页对比度最高的一块**——其余界面保持低对比、平铺，让这一块自然跳出来。它不需要红色警示框，靠对比度和留白就够。
- 桌面端把选席区做成居中定宽内容列（600–640px），花名册网格可以更宽但仍居中收口，不铺满屏宽。
- 图标线性描边 1.5–2px、24×24，仅激活态填充。
- 名字 14/600，`polarity` 一句话 14/400，方法与 id 用等宽 12 且降一档明度。

**只借视觉不借功能**：不要出现 story / explore / profile 这类 IG 的功能概念，不要点赞、粉丝数、follow 按钮、"推荐席位"算法位、热门排序。这个产品卖分歧质量，任何人气信号都会让人按受欢迎度而不是论证强度选人。也不要 Instagram 的 logo、官方渐变或字样。

## Design token

```css
/* 结构：近纯黑逐级抬升，层级主要靠留白与发丝线，不靠背景色差堆叠 */
--page:#07080a;      /* 底 */
--surface:#111319;   /* 抬升一层 */
--surface-2:#16181f; /* 抬升两层，极少用 */
--line:rgba(255,255,255,.13);        /* 发丝线，默认分隔 */
--line-strong:rgba(255,255,255,.24);

/* 文字三级，靠明度拉层级 */
--ink:#f8fafc; --muted:#9aa3af; --faint:rgba(154,163,175,.62);

/* 圆角：容器 12 / 输入框 8 / 按钮与 chip 全圆 */
--radius:12px; --radius-sm:8px; --radius-pill:999px;

--protocol:#C5F23F;  /* 这一屏 = 透镜席环、1.5× 徽章、合法性通过态、焦点环 */
--pass:#34d399; --warn:#fbbf24; --deny:#ef0000;
```

字体：全站 `-apple-system, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif`，
层级靠字重（600 / 400）与明度，不靠换字体。技术标识（`engineering-sre`、`STANCE`）用等宽。
像素字 `"Press Start 2P"` 只保留在计数与轮次编号，中文正文与标题绝不使用。

## 真实数据

**规模（筛选器要按真实比例设计，分布极不均匀）**

- 总计 278 席 = 18 透镜 + 260 领域；47 种推理方法；60 对极性对（15 对跨库）；8 条张力轴；14 个 division
- 张力轴：`expressive-vs-systematic` 124、`growth-vs-trust` 49、`ship-vs-harden` 42、`structure-vs-emergence` 28、`speed-vs-evidence` 19、`capability-vs-safety` 9、`spend-vs-margin` 6、`certainty-vs-tail` **1**
- division：marketing 51、engineering 45、specialized 43、game-development 32、design 24、testing 11、sales 8、support 8、finance 7、paid-media 7、project-management 7、product 6、spatial-computing 6、academic 5

`certainty-vs-tail` 只有 1 席，`expressive-vs-systematic` 有 124 席——**筛选器不能假设各项等宽**，这是设计约束不是数据缺陷。

**已选的三席（默认状态就用这三个）**

```json
[
  {
    "id": "council-taleb", "seatClass": "lens",
    "name": "Nassim Taleb", "displayNameZh": "塔勒布",
    "domain": "Antifragility & tail risk",
    "reasoningMethod": "tail-stress-testing",
    "tensionAxis": "certainty-vs-tail",
    "polarity": "Design for the tail, not the average",
    "polarityPairs": ["council-karpathy", "engineering-sre", "marketing-growth-hacker"],
    "modelTier": "high"
  },
  {
    "id": "engineering-sre", "seatClass": "domain",
    "name": "SRE (Site Reliability Engineer)", "displayNameZh": "SRE工程师",
    "division": "engineering", "emoji": "🛡️", "color": "#e63946",
    "reasoningMethod": "error-budget-accounting",
    "tensionAxis": "ship-vs-harden",
    "polarity": "Reliability is a budget, not a wish",
    "polarityPairs": ["marketing-growth-hacker", "product-sprint-prioritizer", "installer-packaging-engineer", "council-taleb"],
    "modelTier": "mid"
  },
  {
    "id": "compliance-auditor", "seatClass": "domain",
    "name": "Compliance Auditor", "displayNameZh": "合规审计师",
    "division": "specialized", "emoji": "📋", "color": "orange",
    "reasoningMethod": "regulatory-boundary-check",
    "tensionAxis": "growth-vs-trust",
    "polarity": "Where does this stop being allowed?",
    "polarityPairs": ["marketing-growth-hacker", "browser-automation-builder", "council-machiavelli"],
    "modelTier": "mid"
  }
]
```

议题用：**「我们该不该把 agent 框架开源」**。领域权重席 = `compliance-auditor`（本题最贴题的是许可边界）。

**其余席位**从这些真实 id 里取，不要编造：`agents-orchestrator`、`specialized-workflow-architect`、`product-manager`、`product-sprint-prioritizer`、`engineering-ai-engineer`、`engineering-backend-architect`、`engineering-senior-developer`、`testing-reality-checker`、`testing-evidence-collector`、`design-ux-researcher`、`marketing-growth-hacker`、`installer-packaging-engineer`、`prompt-pack-designer`、`specialized-model-qa`、`council-rams`、`council-socrates`、`council-torvalds`、`council-kahneman`。

**跨库极性对（本产品独有，值得在 UI 里显式呈现）**

`council-taleb ↔ engineering-sre`、`council-taleb ↔ marketing-growth-hacker`、`council-machiavelli ↔ compliance-auditor`、`council-rams ↔ engineering-frontend-developer`、`council-socrates ↔ product-manager`、`council-torvalds ↔ design-system-architect`、`council-munger ↔ finance-financial-analyst`、`council-sutskever ↔ engineering-ai-engineer`。

## 状态矩阵

| 状态 | 表现 |
| :--- | :--- |
| 空 panel | 席位条为空态，用环形席位图形（中心节点 + 6 卫星）而不是文字提示；合法性区显示"还没有席位" |
| 合法 | 合法性区柠檬绿通过态，提交按钮可用 |
| **方法碰撞** | 冲突的两席环变 `--warn`，卡片间画出连线并标出重复的方法名；给出替换建议（同 division 或同 tensionAxis 的候选）；提交按钮禁用并说明原因 |
| **权重席未锁** | 提交按钮可用但给出提示：不锁就是"无权重席，平权计票" |
| **权重席已锁** | 双环 + 1.5× 徽章；锁定后该操作变为不可逆的视觉状态（要改必须显式解锁并说明这会重置） |
| 极性对同 provider | 路由预览里该对高亮，说明"同一模型家族会同时扮演正反两方" |
| 筛选无结果 | 空态说明当前筛选组合，并给一键清除 |
| 席位已满 | 继续点选时提示会替换掉谁，而不是静默拒绝 |

## 交互

- 席位条头像可拖拽排序；点击展开档案小卡；小卡里可"锁为权重席"、"移出"。
- 筛选器吸顶，多选，显示当前命中数（如"命中 42 / 278"）。
- 方法碰撞的提示可点击 → 直接跳到建议的替换席位。
- 模式切换会改变推荐配比，切换时要说明配比变化，不要静默改选。
- 全部可 Tab 到达，焦点环 2px `--protocol`。

## 硬约束

1. 单文件 HTML，内联全部资源，不引用任何外部 CDN / 字体 / 图片主机。
2. 深色默认，同时实现浅色模式。
3. 页面本体不横向滚动；席位条与花名册在各自容器里滚。375px 宽仍可用。
4. 只用上面给出的真实席位 id 与数据，**不要编造席位**。
5. 界面文案中文，技术标识保持英文。
6. 静止截图里就能分辨所有席位状态——不能只靠动画。实现 `prefers-reduced-motion`。
7. 柠檬绿只出现在：透镜席环、1.5× 徽章、合法性通过态、焦点环。
8. **只借视觉不借功能**：不得出现 IG 的功能概念（story / feed / explore / profile / archive / highlights）或社交功能元素（点赞、粉丝、follow、分享、表情反应、热门排序），也不得出现 Instagram 的 logo、官方渐变或字样。
9. **表面保持平**：不用卡片框与阴影，分隔靠留白与发丝线；桌面端内容列居中定宽 600–640px，不铺满屏宽。

## 验收

- [ ] 能不能在 3 秒内看出这一桌里哪些是透镜席、哪些是领域席
- [ ] 能不能在 3 秒内看出这个 panel 现在合不合法、不合法是因为什么
- [ ] 方法碰撞发生时，是否同时给出了「冲突的是哪两席 + 重复的哪个方法 + 换谁」
- [ ] 领域权重席是否明显到不会被忽略，且能看出它已被锁定
- [ ] 278 席的筛选器在真实分布下是否还好用（尤其 1 席的 `certainty-vs-tail` 和 124 席的 `expressive-vs-systematic`）
- [ ] 关掉动效后信息有没有丢失
- [ ] 表面是平的：没有卡片框、没有阴影；桌面端内容列居中定宽，没有铺满屏宽
- [ ] 头像正圆，环与头像之间留了 2px 间隙
- [ ] 全篇没有 IG 的功能概念（story / feed / profile / archive）与社交元素（点赞 / 粉丝 / follow / 热门排序）

---

# 02 · 会议舞台（Stage）

你是一名资深产品设计师兼前端工程师。请为 **Council Chamber** 设计并实现「会议舞台」界面的高保真原型。

产出一个**单文件 HTML**（内联全部 CSS/JS，不引用任何外部资源）。房间与角色用内联 SVG / CSS 绘制。

## 这一屏在回答什么

会议正在进行。这一屏替用户回答：**现在谁在说话，其他人处于什么状态，这场会议进行到哪了？**

它是"看得见的会议"，但**不是娱乐动画**——文字实录才是交付物（见 `03-feed.md`）。舞台的职责是让十个席位的状态一眼可扫。

## 空间规格（照做，不要自创布局）

竖向长桌，高位斜俯视。**11 个座位**：主持人在正上方短边居中，左右两侧各 5 席。舞台宽高比 **3:2**，锚点用百分比。

```json
{
  "host":  { "x": 50,   "y": 13.6, "scale": 0.74, "depth": 42,  "facing": "down"  },
  "left":  [
    { "x": 35.7, "y": 23.7, "scale": 0.77, "depth": 64,  "facing": "right" },
    { "x": 33.4, "y": 34.6, "scale": 0.82, "depth": 76,  "facing": "right" },
    { "x": 31.9, "y": 46.5, "scale": 0.89, "depth": 88,  "facing": "right" },
    { "x": 30.2, "y": 59.4, "scale": 0.96, "depth": 102, "facing": "right" },
    { "x": 29.2, "y": 73.2, "scale": 1.06, "depth": 118, "facing": "right" }
  ],
  "right": [
    { "x": 64.3, "y": 23.7, "scale": 0.77, "depth": 64,  "facing": "left" },
    { "x": 66.6, "y": 34.6, "scale": 0.82, "depth": 76,  "facing": "left" },
    { "x": 68.1, "y": 46.5, "scale": 0.89, "depth": 88,  "facing": "left" },
    { "x": 69.8, "y": 59.4, "scale": 0.96, "depth": 102, "facing": "left" },
    { "x": 70.8, "y": 73.2, "scale": 1.06, "depth": 118, "facing": "left" }
  ]
}
```

**层序**（`depth` 越大画得越靠上，"y 越大、越靠下的行盖住上面的行"）：

```
房间背景 (z=0) → 入场门 (z=8) → 椅背 (depth−2) → 角色 (depth) → 椅前 (depth+2) → 桌面遮挡 → 发言卡
```

椅前与桌面遮挡是**让角色坐进椅子、身体被桌沿挡住**的关键，不要省掉——省掉之后角色会像贴在桌子上的纸片。

## 角色形象

仓库里已有的美术方向：**低饱和灰白奶牛剪影**，5 种体型（`standard` / `round` / `tall` / `small` / `sturdy`），坐姿 + 4 个动作（`talk` / `nod` / `challenge` / `think`）+ 4 帧行走。

体型策略是硬规则：**只有颜色、小配件、外部铭牌可以随人格变，不给每个人格新建体型。** 278 个席位不可能有 278 种身体。

不要用纯黑剪影配大色块身体条（那是被否掉的旧方向）。用低饱和灰白身体 + 小配件 + 外部铭牌。

## 必须可见的信息（按优先级）

1. **当前发言人**——高亮 + 发言卡（气泡），气泡文字打字机推进。
2. **十席状态**——谁在思考、谁是氛围席、氛围席是什么状态。
3. **会议进度**——第几条 / 共几条、当前阶段（开场 / 实时讨论 / 投票 / 总结）。
4. **议题**——房间正上方的大屏。
5. **席位铭牌**——中文展示名 + 职位，坐在椅子外侧。

## 视觉风格要点

- **房间是 full-bleed 固定比例块**（3:2），圆角 0–4px，接近直角。它是全页唯一亮区，四周直接是暗底，不加边框不加阴影。
- **席位环条**：房间上方一条横向滚动的正圆头像行，环 2px 且与头像留 2px 间隙。这条是小屏下十席状态的主要载体——舞台缩小后看不清，环条不会。
- **铭牌用 pill**（全圆角），底色半透明深色 + 12px 文字，不加描边。
- **发言卡不用气泡尖角与描边**：一块低对比度浮层，头像 + 名字(14/600) + 职位(12/`--muted`) + 正文(14/1.6)，正文下一行是 pill 形态的证据标签。
- **播放控制条**用 24×24 线性图标，描边 1.5–2px，仅激活态填充；不要拟物按钮。
- 进度用极细的分段条，不用百分比数字块。
- 桌面端整个舞台区居中定宽收口，两侧留白。

**只借视觉不借功能**：不要出现 story / feed / post 这类 IG 的功能概念，不要点赞、粉丝数、follow、表情反应堆、"最佳发言"排序。也不要 Instagram 的品牌元素。

## Design token

```css
/* 结构：近纯黑逐级抬升，层级主要靠留白与发丝线，不靠背景色差堆叠 */
--page:#07080a;      /* 底 */
--surface:#111319;   /* 抬升一层 */
--surface-2:#16181f; /* 抬升两层，极少用 */
--line:rgba(255,255,255,.13);        /* 发丝线，默认分隔 */
--line-strong:rgba(255,255,255,.24);
--stage:#f4f6f8;     /* 会议室房间 —— 全局唯一亮区 */

/* 文字三级，靠明度拉层级 */
--ink:#f8fafc; --muted:#9aa3af; --faint:rgba(154,163,175,.62);

/* 圆角：容器 12 / 输入框 8 / 按钮与 chip 全圆 */
--radius:12px; --radius-sm:8px; --radius-pill:999px;

--protocol:#C5F23F;  /* 这一屏 = 透镜席环、1.5× 徽章、焦点环 */
--pass:#34d399; --warn:#fbbf24;
```

字体：全站 `-apple-system, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif`，
层级靠字重（600 / 400）与明度，不靠换字体。技术标识（`engineering-sre`、`STANCE`）用等宽。
像素字 `"Press Start 2P"` 只保留在计数与轮次编号，中文正文与标题绝不使用。

房间是亮的（`#f4f6f8`：白桌、浅灰椅、淡蓝灰阴影、左上角散射光、桌椅下柔和接触阴影），外壳是暗的。**这个明暗对比本身就是产品叙事**：暗色是分析仪器，亮色是会议现场。

## 真实数据

议题：**「我们该不该把 agent 框架开源」**

十席入座（`lane` 决定左右，顺序即入座顺序）：

```json
{
  "host":                          { "name": "主持人",     "title": "会议主持",              "lane": "center", "seatClass": "host" },
  "council-taleb":                 { "name": "塔勒布",     "title": "Antifragility & tail risk", "lane": "left",  "seatClass": "lens" },
  "engineering-sre":               { "name": "SRE工程师",  "title": "SRE (Site Reliability Engineer)", "lane": "right", "seatClass": "domain", "emoji": "🛡️" },
  "compliance-auditor":            { "name": "合规审计师", "title": "Compliance Auditor",     "lane": "left",  "seatClass": "domain", "emoji": "📋", "weight": 1.5 },
  "agents-orchestrator":           { "name": "智体编排师", "title": "Agents Orchestrator",    "lane": "right", "seatClass": "domain" },
  "specialized-workflow-architect":{ "name": "流程架构师", "title": "Workflow Architect",     "lane": "left",  "seatClass": "domain" },
  "product-manager":               { "name": "产品经理",   "title": "Product Manager",        "lane": "right", "seatClass": "domain" },
  "engineering-ai-engineer":       { "name": "AI工程师",   "title": "AI Engineer",  "lane": "left",  "seatClass": "ambient", "ambientState": "zzz",      "ambientLabel": "睡觉中",   "canSpeak": false },
  "engineering-backend-architect": { "name": "后端架构师", "title": "Backend Architect", "lane": "right", "seatClass": "ambient", "ambientState": "nod",      "ambientLabel": "对对对",   "canSpeak": true },
  "engineering-senior-developer":  { "name": "资深开发者", "title": "Senior Developer", "lane": "left",  "seatClass": "ambient", "ambientState": "thinking", "ambientLabel": "再想想",   "canSpeak": true },
  "testing-reality-checker":       { "name": "现实核查员", "title": "Reality Checker",  "lane": "right", "seatClass": "ambient", "ambientState": "reserve",  "ambientLabel": "保留意见", "canSpeak": true }
}
```

当前发言（第 2 / 8 条，`council-taleb` 正在说，动作 `talk`）：

> 先分清域：开源不是 Mediocristan 的小赌注，它的下行是无界的。协议一旦公开，任何一个上游许可冲突都不是罚款问题，而是必须回收整个发行版。我要的是 barbell：协议层完全开放，资产层完全不开放，中间地带一寸都不要——中间地带正是既拿不到社区收益、又扛下全部合规尾部的位置。

证据标签：`strategic`（战略）。此刻 `engineering-sre` 处于思考态。

## 氛围席状态（不是哑占位）

| state | 铭牌 | 能否发言 | 视觉 |
| :--- | :--- | :--- | :--- |
| `nod` | 对对对 | 可以 | 环 40% 透明；偶发点头动作 |
| `reserve` | 保留意见 | 可以 | 环 40% 透明 |
| `thinking` | 再想想 | 可以 | 环 40% 透明 + `think` 动作 |
| `phone` | 看手机 | 不可以 | 环 20% 透明 + 灰度 + 手机小图标 |
| `zzz` | 睡觉中 | 不可以 | 环 20% 透明 + 灰度 + 睡眠气泡 |

它们在计票里也有语义（`nod` 跟随显式多数按低置信计，其余弃权但计入总权重），但那属于 `04-tally.md`；这一屏只要把状态**看得出来**。

## 状态矩阵

| 状态 | 表现 |
| :--- | :--- |
| 会前 | 空房间 + 席位陆续入场（入场门在 `x:50, y:94`，顺序：host → left-1 → right-1 → left-2 → …） |
| 思考中 | 该席虚线环缓慢旋转 + 气泡显示省略号动画；**其他席位保持可读** |
| 发言中 | 该席高亮、微放大、`talk` 动作；发言卡打字机推进 |
| 质询 | 发言席与被质询席之间画连线；发言席用 `challenge` 动作 |
| **匿名轮** | 席位环变虚、头像替换为遮罩块、铭牌显示 `Member B` —— **绝不能显示真名，hover 与 tooltip 也不行** |
| 投票中 | 大屏切到投票，每席出现立场标记 |
| 已结束 | 停在最后一条，进度条走满，出现"查看裁决书"入口 |
| 无美术资源 | 降级为纯几何：圆形头像 + 矩形桌 + 铭牌。**降级形态也要能用**，不要白屏 |

## 交互

- 播放控制：上一条 / 下一条 / 暂停；时间轴可点可拖。
- 点席位 → 侧栏出该席档案（`polarity` 一句话 + 推理方法 + 本场发言数）。
- 席位环条与舞台座位双向联动。
- 全部可 Tab；焦点环 2px `--protocol`。
- 小屏（< 768px）：舞台缩为概览，席位环条与发言卡上浮为主界面。

## 硬约束

1. 单文件 HTML，内联全部资源，房间与角色用 SVG/CSS 绘制，不引用外部图片。
2. 深色外壳 + 亮色房间；同时实现浅色模式（浅色模式下外壳变浅，房间保持亮，**对比关系不能反转**）。
3. 页面本体不横向滚动，375px 宽仍可用。
4. 只用上面给出的真实席位与发言，不要编造。
5. 界面文案中文，技术标识英文。
6. 静止截图里能分辨全部席位状态；实现 `prefers-reduced-motion`（关掉呼吸、旋转、打字机，**保留全部静止态编码**）。
7. 匿名轮不得以任何方式泄露真实身份。
8. 不要 5 种以外的体型，不要给每个人格新建身体。
9. **只借视觉不借功能**：不得出现 IG 的功能概念（story / feed / explore / profile / archive / highlights）或社交功能元素（点赞、粉丝、follow、分享、表情反应、热门排序），也不得出现 Instagram 的 logo、官方渐变或字样。
10. **表面保持平**：不用卡片框与阴影，分隔靠留白与发丝线；桌面端内容列居中定宽 600–640px，不铺满屏宽。

## 验收

- [ ] 能不能在 3 秒内看出现在谁在说话
- [ ] 能不能在 3 秒内数出有几席在思考、几席是氛围席、氛围席各是什么状态
- [ ] 角色是不是真的"坐进"椅子里（椅前 + 桌沿遮挡都在）
- [ ] 暗壳与亮台的对比是否成立，房间是不是全屏唯一亮区
- [ ] 匿名轮下，能否通过任何方式（hover / tooltip / DOM / 环条）看到真名——**能看到就是失败**
- [ ] 375px 宽下十席状态是否仍可扫读
- [ ] 关掉动效后信息有没有丢失
- [ ] 表面是平的：没有卡片框、没有阴影；桌面端内容列居中定宽，没有铺满屏宽
- [ ] 头像正圆，环与头像之间留了 2px 间隙
- [ ] 全篇没有 IG 的功能概念（story / feed / profile / archive）与社交元素（点赞 / 粉丝 / follow / 热门排序）

---

# 03 · 会议实录（Feed）

你是一名资深产品设计师兼前端工程师。请为 **Council Chamber** 设计并实现「会议实录」界面的高保真原型。

产出一个**单文件 HTML**（内联全部 CSS/JS，不引用任何外部资源）。

## 这一屏在回答什么

**这才是真正的交付物。** 舞台动画只是旁观窗口，用户真正要读、要引用、要转给同事的是这份文字实录。

它替用户回答：**每个人凭什么这么判断，谁反驳了谁，立场有没有变。**

## 产品背景

十席同桌，两类席位：

- **认知透镜席**提供*怎么想*（塔勒布的尾部风险、拉姆斯的用户克制）
- **领域专家席**提供*懂什么*（SRE 的错误预算、审计师的许可边界）

三个必须在实录里看得见的协议机制：

1. **证据标签**——每条发言标注其主张类型：`empirical` 实证 / `mechanistic` 机理 / `strategic` 战略 / `ethical` 伦理 / `heuristic` 经验。作用是暴露**推理单一化**：一个十席领域专家的会议如果一条 `strategic` 或 `ethical` 都没有，那是 panel 的问题，不是议题的问题。UI 要让这件事看得见。
2. **匿名交叉质询轮**——某一轮里席位身份对彼此遮蔽，只能称 `Member B` / `Member C`。目的是让人按论证质量而不是身份来判断。
3. **换铭牌测试**——每条非主持发言都应通过"把铭牌换成别人这句话还成立吗"的检验。成立就是路人发言。实录要让专业依据凸显出来。

## 必须可见的信息（按优先级）

1. **发言本身**——正文可读性第一。中文长段落，行高与字号要为**连续阅读**优化，不是为密度。
2. **谁在说 + 什么身份**——头像、中文展示名、职位、席位类别。
3. **证据标签**——每条一枚 chip。
4. **匿名状态**——匿名轮的发言必须显示遮罩名。
5. **回应关系**——谁在反驳谁、谁被谁加强。
6. **证据构成概览**——全场标签分布，让推理单一化可见。

## 视觉风格要点

- **单列定宽阅读列，桌面端 600–640px 居中**，两侧留白。这是全套里最需要克制宽度的一屏——中文长段落超过 640px 就开始难读。
- **条目之间不用卡片框**。头像在左（正圆，40px，环 1.5–2px 且留 2px 间隙），内容在右，条目之间靠 16–24 的留白与 1px 发丝线分隔。
- **字重承担层级**：名字 14/600，职位 12/`--muted`，正文 14/400 行高 1.6，时间与 id 12/`--faint`。不靠字号堆叠。
- **证据标签是 pill chip**：全圆角、12px、描边 1px + 文字同色，不填充实底（填充会太抢正文）。
- **回应关系用行内标记**，不是引用块：被引用的 `Member C` 做成可点的下划线文字，点击平滑滚动定位。
- **证据构成是一条极细的比例带**（高 4–6px，全圆角）加一行小字计数，不用饼图、不用卡片。
- 正文用 `--font-sans`，绝不用像素字。

**只借视觉不借功能**：不要出现 comments、feed、story 这类 IG 的功能概念，不要点赞、"最佳回复"、表情反应、按热度排序、无限下拉。实录是**有限且完整**的，必须能看到"共 8 条"这种确定的边界。也不要 Instagram 的品牌元素。

## Design token

```css
/* 结构：近纯黑逐级抬升，层级主要靠留白与发丝线，不靠背景色差堆叠 */
--page:#07080a;      /* 底 */
--surface:#111319;   /* 抬升一层 */
--surface-2:#16181f; /* 抬升两层，极少用 */
--line:rgba(255,255,255,.13);        /* 发丝线，默认分隔 */
--line-strong:rgba(255,255,255,.24);

/* 文字三级，靠明度拉层级 */
--ink:#f8fafc; --muted:#9aa3af; --faint:rgba(154,163,175,.62);

/* 圆角：容器 12 / 输入框 8 / 按钮与 chip 全圆 */
--radius:12px; --radius-sm:8px; --radius-pill:999px;

--protocol:#C5F23F;  /* 这一屏 = 透镜席 chip、焦点环 */
```

字体：全站 `-apple-system, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif`，
层级靠字重（600 / 400）与明度，不靠换字体。技术标识（`engineering-sre`、`STANCE`）用等宽。
像素字 `"Press Start 2P"` 只保留在计数与轮次编号，中文正文与标题绝不使用。

证据标签配色（**同时要有文字，不能只靠颜色区分**）：

| label | 中文 | 色 |
| :--- | :--- | :--- |
| `empirical` | 实证 | `#34d399` |
| `mechanistic` | 机理 | `#7dd3fc` |
| `strategic` | 战略 | `#fcd34d` |
| `ethical` | 伦理 | `#f9a8d4` |
| `heuristic` | 经验 | `#cbd5e1` |

## 真实数据（完整一场会议，8 条）

议题：**「我们该不该把 agent 框架开源」**

```json
[
  { "id": "turn-001", "speakerId": "host", "name": "主持人", "title": "会议主持",
    "type": "control", "phase": "控场",
    "text": "大家好，本次会议的主题是：我们该不该把 agent 框架开源。今天只判断一件事：开源协议层还是整体闭源。先请各位从自己的专业口径说清楚担心什么。" },

  { "id": "turn-002", "speakerId": "council-taleb", "name": "塔勒布", "title": "Antifragility & tail risk",
    "seatClass": "lens", "type": "speak", "evidenceLabel": "strategic",
    "reasoningMethod": "tail-stress-testing",
    "text": "先分清域：开源不是 Mediocristan 的小赌注，它的下行是无界的。协议一旦公开，任何一个上游许可冲突都不是罚款问题，而是必须回收整个发行版。我要的是 barbell：协议层完全开放，资产层完全不开放，中间地带一寸都不要——中间地带正是既拿不到社区收益、又扛下全部合规尾部的位置。" },

  { "id": "turn-003", "speakerId": "engineering-sre", "name": "SRE工程师", "title": "SRE (Site Reliability Engineer)",
    "seatClass": "domain", "type": "speak", "evidenceLabel": "empirical",
    "reasoningMethod": "error-budget-accounting",
    "text": "从错误预算看，开源协议层等于把 issue 流量接到我们没有 SLO 的入口上。现在没有对外的响应承诺，社区提一个复现不了的 bug，我们就得从生产错误预算里挪人去查。我不反对开源，但要求先定两件事：对外 issue 的响应目标写进 SLO，以及一条明确的「不支持」边界，否则第一个季度就会用生产可用性去补社区响应。" },

  { "id": "turn-004", "speakerId": "compliance-auditor", "name": "合规审计师", "title": "Compliance Auditor",
    "seatClass": "domain", "weight": 1.5, "type": "speak", "evidenceLabel": "ethical",
    "reasoningMethod": "regulatory-boundary-check",
    "text": "边界在上游许可，不在我们的意愿。260 份角色卡是从第三方仓库导入的，归属信息目前只活在一个 manifest 字段里。开源之前必须做到：许可链可追溯到原仓库与 commit、NOTICE 文件随发行版走、并且任何再分发都不改写原始署名。做不到这三条，开源协议层就是在替上游承担我们没有资格承担的责任。" },

  { "id": "turn-005", "speakerId": "engineering-sre", "anonymizedAs": "Member B",
    "seatClass": "domain", "type": "challenge", "evidenceLabel": "mechanistic",
    "respondsTo": "Member C",
    "text": "我最不同意 Member C 的排序。许可可追溯是必要条件，但它是一次性工作；响应承诺是持续负债。把一次性工作当成唯一门槛，会让我们在合规通过的当天就开始透支错误预算。Member A 的 barbell 反而强化了我的点：中间地带的成本主要落在运维，不在法务。" },

  { "id": "turn-006", "speakerId": "compliance-auditor", "anonymizedAs": "Member C",
    "seatClass": "domain", "type": "challenge", "evidenceLabel": "ethical",
    "respondsTo": "Member B",
    "text": "接受 Member B 的时间尺度区分，我修正自己的排序：两条并列，不是许可优先。但我不接受把许可称为一次性——上游仓库还在更新，我们每次同步都要重新核对。我的立场更新为：许可可追溯 + 对外响应边界，两条都进验收，缺一条就不开源。" },

  { "id": "host-vote-1", "speakerId": "host", "name": "主持人", "title": "会议主持",
    "type": "vote", "phase": "投票",
    "text": "现在开始第 1 轮投票。请各位给出立场、置信度，以及这是否是你眼中的不可接受项。" },

  { "id": "host-final", "speakerId": "host", "name": "主持人", "title": "会议主持",
    "type": "conclusion", "phase": "总结",
    "text": "加权计票 3.75 已越过 3.67 的阈值，共识成立，本轮不再进入下一轮发言。少数派意见保留在纪要里：整体闭源一方担心资产层边界会被逐步侵蚀。" }
]
```

**证据构成**（本场）：strategic 1、empirical 1、ethical 2、mechanistic 1、heuristic 0、主持人控场turn 3 条不计。

注意 `turn-005` / `turn-006`：这是匿名交叉质询轮。它们的 `speakerId` 在数据里存在（供事后审计），但 **UI 必须显示 `anonymizedAs` 而不是真名**。

## 状态矩阵

| 状态 | 表现 |
| :--- | :--- |
| 会议进行中 | 最新一条打字机推进；上方有"实时"指示 |
| 某席思考中 | 该席位置出现占位条 + 省略号，**不是骨架屏闪烁**（会议在等一个人想清楚，不是在加载） |
| **匿名轮** | 头像遮罩、名字显示 `Member B`、职位显示"身份已遮蔽"、加遮罩图标；轮次开始处有一条分隔说明「本轮身份对彼此遮蔽」 |
| 匿名轮结束 | 分隔说明「身份已恢复」；**已发生的匿名发言仍保持遮罩**（那是当时的事实） |
| 立场更新 | `turn-006` 这类明确修正立场的发言，用与普通发言不同的静止态标记（如左侧竖条 + "立场更新"标） |
| 推理单一化 | 某类标签占比 > 80% 时，证据构成带给出警示态与一句说明 |
| 空实录 | "正在等待第一条发言"，不要骨架屏 |
| 已结束 | 顶部显示"共 8 条 · 已结束"，出现裁决书入口 |

## 交互

- 点席位环条某席 → 筛出他的全部发言；再点取消。
- 点证据标签 → 筛出同类标签的全部发言。
- 点 `Member C` 这类被引用者 → 平滑滚动定位到那条并高亮。
- 长发言默认全展开（这是阅读界面，不是流式浏览），但提供"折叠全部"。
- 支持复制单条与复制全场（带席位名与标签的纯文本）。
- 全部可 Tab；焦点环 2px `--protocol`。

## 硬约束

1. 单文件 HTML，内联全部资源，不引用外部 CDN / 字体 / 图片。
2. 深色默认，同时实现浅色模式。
3. 页面本体不横向滚动，375px 宽仍可读。
4. 只用上面 8 条真实发言，**不要编造发言，不要截断正文**。
5. 界面文案中文，技术标识英文。
6. 证据标签不能只靠颜色区分，必须带文字。
7. 匿名轮不得以任何方式泄露真名——包括 hover、tooltip、DOM 属性、复制出的文本。
8. 实现 `prefers-reduced-motion`。
9. **只借视觉不借功能**：不得出现 IG 的功能概念（story / feed / explore / profile / archive / highlights）或社交功能元素（点赞、粉丝、follow、分享、表情反应、热门排序），也不得出现 Instagram 的 logo、官方渐变或字样。
10. **表面保持平**：不用卡片框与阴影，分隔靠留白与发丝线；桌面端内容列居中定宽 600–640px，不铺满屏宽。

## 验收

- [ ] 连续读完 8 条是否舒服（这是阅读界面，字号行高比密度重要）
- [ ] 能不能在 3 秒内看出哪条是透镜席说的、哪条是领域席说的
- [ ] 能不能一眼看出全场证据构成，以及有没有推理单一化
- [ ] 匿名轮是否**真的**匿名（试着 hover、右键检查、复制文本，任何一处泄露真名就是失败）
- [ ] `turn-006` 的"立场更新"是否在静止态下就能看出来
- [ ] 复制出的纯文本是否可直接贴进会议纪要
- [ ] 表面是平的：没有卡片框、没有阴影；桌面端内容列居中定宽，没有铺满屏宽
- [ ] 头像正圆，环与头像之间留了 2px 间隙
- [ ] 全篇没有 IG 的功能概念（story / feed / profile / archive）与社交元素（点赞 / 粉丝 / follow / 热门排序）

---

# 04 · 加权计票（Weighted Tally）

你是一名资深产品设计师兼前端工程师。请为 **Council Chamber** 设计并实现「加权计票」界面的高保真原型。

产出一个**单文件 HTML**（内联全部 CSS/JS，不引用任何外部资源）。

## 这一屏在回答什么

**这一屏是整个产品最需要被设计对的地方。** 它替用户回答：**这场会议到底达成共识了没有，凭什么说达成了。**

普通的投票界面画一个百分比条就完了。这里不行，因为这不是普通投票：

- 计的是**权重**不是人头
- 有一条**明确的 2/3 阈值**，越过才算共识
- **弃权计入分母**——半心半意的会议是抬高自己的门槛，不是让共识更容易
- **没越过就如实报告分裂**，不再开一轮把人说服

## 计票规则（照实现，这是产品的核心逻辑）

```
基础权重  每席 1.0，领域权重席 1.5
置信系数  high 1.0 / med 0.75 / low 0.5
投票权重  基础权重 × 置信系数
W_total   所有席位的「基础权重」之和  ← 注意：不打置信折扣
W_option  支持该选项的席位「投票权重」之和
共识条件  W_option ≥ (2/3) × W_total
```

`W_total` 用基础权重是**刻意的**：否则一屋子低置信的席位会把分母缩小，从而伪造出共识。用基础权重当分母，犹豫的议会就会自动抬高自己的门槛，最后escalate 给用户去决定，而不是硬凑一个结论。

弃权（`abstain`）不计入任何选项，但**按完整基础权重计入 `W_total`**。

`DEALBREAKER: yes` 表示该席认为对立选项是**主动有害**而不只是次优。即使被压倒性票数否决，它也必须进少数派报告。

## 必须可见的信息（按优先级）

1. **越没越过阈值**——这是唯一的头号问题。
2. **阈值线在哪**——必须是条形上一根实际画出来的刻线，不是文字说明。
3. **每席投了什么、置信多少、权重多少**——可审计，不能只给汇总。
4. **哪席是 1.5× 权重席**。
5. **有没有 dealbreaker**。
6. **弃权占了多少分母**——这是最容易被藏起来、也最需要看见的数。

## 视觉风格要点

- **计票条扁平、无边框、全圆角**，高 8–10px，未达阈值用低明度灰、越过阈值用 `--pass`。条本身不加阴影不加渐变。
- **阈值刻线是整屏对比度最高的元素**：2px 的 `--protocol` 竖线跨过条形，上下略微出头。整屏其余部分保持低对比、平铺，让这根线自然成为视觉焦点——它不需要标签或箭头去指它。
- **每席立场行不用卡片**：正圆头像（32px，环与头像留 2px 间隙）+ 名字 14/600 + 立场 14/400 + 置信 chip，行间靠发丝线分隔。
- **置信度用形状与填充度**，不只用颜色：high 实心圆、med 半填充、low 仅描边。色盲用户必须能读。
- **权重数字用等宽字体**右对齐，让 `1.50 / 0.75 / 0.50` 竖向对齐可比。
- 大号计数（`3.75 / 5.50`）可以用像素字，这是它在本套设计里为数不多的合理位置。
- 桌面端整块居中定宽 600–640px。

**只借视觉不借功能**：不要把票数做成点赞样式，不要多数派庆祝动效，不要把少数派收进折叠区——少数派报告是产品价值的一部分，不是异常态。不要出现 poll、story 这类 IG 的功能概念，也不要它的品牌元素。

## Design token

```css
/* 结构：近纯黑逐级抬升，层级主要靠留白与发丝线，不靠背景色差堆叠 */
--page:#07080a;      /* 底 */
--surface:#111319;   /* 抬升一层 */
--surface-2:#16181f; /* 抬升两层，极少用 */
--line:rgba(255,255,255,.13);        /* 发丝线，默认分隔 */
--line-strong:rgba(255,255,255,.24);

/* 文字三级，靠明度拉层级 */
--ink:#f8fafc; --muted:#9aa3af; --faint:rgba(154,163,175,.62);

/* 圆角：容器 12 / 输入框 8 / 按钮与 chip 全圆 */
--radius:12px; --radius-sm:8px; --radius-pill:999px;

--protocol:#C5F23F;  /* 这一屏 = 阈值刻线、1.5× 徽章、焦点环。阈值线是柠檬绿最重要的一次出场 */
--deny:#ef0000;      /* A 面 */
--vote-b:#31ff68;    /* B 面 */
```

字体：全站 `-apple-system, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif`，
层级靠字重（600 / 400）与明度，不靠换字体。技术标识（`engineering-sre`、`STANCE`）用等宽。
像素字 `"Press Start 2P"` 只保留在计数与轮次编号，中文正文与标题绝不使用。

置信度用**形状**区分，不只用颜色：high = 实心、med = 半填充、low = 描边。色盲用户必须能读。

## 真实数据

议题：**「我们该不该把 agent 框架开源」**　选项 A：开源协议层，闭源资产层　选项 B：整体闭源

```json
{
  "options": { "开源协议层": 3.75, "整体闭源": 0.75 },
  "wTotal": 5.5,
  "threshold": 3.67,
  "domainWeightSeat": "compliance-auditor",
  "consensusReached": true,
  "stances": [
    { "roleId": "compliance-auditor", "name": "合规审计师", "seatClass": "domain",
      "stance": "开源协议层", "confidence": "high", "dealbreaker": false,
      "baseWeight": 1.5, "voteWeight": 1.5 },
    { "roleId": "council-taleb", "name": "塔勒布", "seatClass": "lens",
      "stance": "开源协议层", "confidence": "high", "dealbreaker": true,
      "baseWeight": 1.0, "voteWeight": 1.0 },
    { "roleId": "engineering-sre", "name": "SRE工程师", "seatClass": "domain",
      "stance": "开源协议层", "confidence": "med", "dealbreaker": false,
      "baseWeight": 1.0, "voteWeight": 0.75 },
    { "roleId": "agents-orchestrator", "name": "智体编排师", "seatClass": "domain",
      "stance": "开源协议层", "confidence": "low", "dealbreaker": false,
      "baseWeight": 1.0, "voteWeight": 0.5 },
    { "roleId": "specialized-workflow-architect", "name": "流程架构师", "seatClass": "domain",
      "stance": "整体闭源", "confidence": "med", "dealbreaker": false,
      "baseWeight": 1.0, "voteWeight": 0.75 }
  ]
}
```

核对：`1.5 + 1.0 + 0.75 + 0.5 = 3.75 ≥ 3.67` → **共识成立**。差额只有 `0.08`——界面要让这种"险过"看得出来，不能画成压倒性胜利。

**氛围席的计票语义**（本场 5 个正式席之外还有氛围席，界面要能展示它们如何进入分母）：

| state | 中文 | 归一到 | 权重 |
| :--- | :--- | :--- | :--- |
| `nod` | 对对对 | 跟随显式正式多数 | low → 0.5 |
| `reserve` | 保留意见 | 弃权 | 计入 `wTotal` |
| `thinking` | 再想想 | 弃权 | 计入 `wTotal` |
| `phone` | 看手机 | 弃权 | 计入 `wTotal` |
| `zzz` | 睡觉中 | 弃权 | 计入 `wTotal` |

## 状态矩阵

**这一屏的状态矩阵就是它的设计难点，逐个做出来。**

| 状态 | 表现 |
| :--- | :--- |
| **险过**（本场，3.75 vs 3.67） | 条为 `--pass`，阈值线在条内靠右；明确显示"超出 0.08"。**不要做成压倒性胜利的视觉** |
| **压倒性通过** | 同为通过态，但差额大。与险过用同一套编码，靠数字与线的位置区分，不要换一套更"庆祝"的样式 |
| **未达成共识（分裂）** | 所有选项条都停在阈值线左侧；顶部明确写「未达成共识 — 分歧原样交回」；**不要显示"领先者"**，不要暗示某个选项快赢了；两个选项各自的最强论点并列展示 |
| **恰好等于阈值** | `≥` 成立即通过，但要显式标注"恰好达线" |
| **全员弃权** | `W_option` 全为 0，`wTotal` 仍是完整值；说明"没有选项获得任何权重" |
| **有 dealbreaker** | 该席立场行加显著标记；顶部提示"有 1 席认为对立方案主动有害，已进入少数派报告"——**通过时也要显示**，这是最容易被吞掉的信息 |
| **权重席为无** | 显示"无领域权重席（贴题度相当）"，全部按 1.0 计 |
| 投票进行中 | 已投席位逐个点亮，未投的保持待定；条形随之增长；阈值线**从一开始就在那**，不是最后才出现 |

## 交互

- 悬停/点击某席立场行 → 高亮它在条形里贡献的那一段。
- 点击阈值线 → 展开算式说明（`W_total`、2/3、当前差额）。
- 切换"按权重 / 按人头"两种视图 → 直观展示两者结论可能不同（这是很好的教育性交互）。
- 展开弃权明细，看清楚分母是怎么来的。
- 全部可 Tab；焦点环 2px `--protocol`。

## 硬约束

1. 单文件 HTML，内联全部资源。
2. 深色默认，同时实现浅色模式。
3. 页面本体不横向滚动，375px 宽仍可用。
4. 用上面的真实数据；数字必须自洽（各席投票权重之和 = 选项权重）。
5. 界面文案中文，`STANCE` / `CONFIDENCE` / `DEALBREAKER` 保持英文原样。
6. **阈值线必须是条形上实际画出来的刻线**，越线与未越线是两种静止态（颜色 + 形状），不靠动画区分。
7. 置信度不能只靠颜色区分。
8. 实现 `prefers-reduced-motion`。
9. 不要庆祝动效，不要折叠少数派。
10. **只借视觉不借功能**：不得出现 IG 的功能概念（story / feed / explore / profile / archive / highlights）或社交功能元素（点赞、粉丝、follow、分享、表情反应、热门排序），也不得出现 Instagram 的 logo、官方渐变或字样。
11. **表面保持平**：不用卡片框与阴影，分隔靠留白与发丝线；桌面端内容列居中定宽 600–640px，不铺满屏宽。

## 验收

- [ ] 能不能在 3 秒内看出「达成共识了没有」
- [ ] 阈值线是不是真的画出来了，位置对不对（3.67 / 5.50 ≈ 66.7%）
- [ ] **险过（超 0.08）看起来像不像险过**——如果它看着像压倒性胜利，这一屏就失败了
- [ ] 「未达成共识」态里，有没有不小心暗示某个选项领先
- [ ] 弃权对分母的贡献能不能查得到
- [ ] dealbreaker 在**通过**的情况下是否依然显眼
- [ ] 切到"按人头"视图时，能不能看出结论可能不一样
- [ ] 色盲模式下置信度还分得清吗
- [ ] 表面是平的：没有卡片框、没有阴影；桌面端内容列居中定宽，没有铺满屏宽
- [ ] 头像正圆，环与头像之间留了 2px 间隙
- [ ] 全篇没有 IG 的功能概念（story / feed / profile / archive）与社交元素（点赞 / 粉丝 / follow / 热门排序）

---

# 05 · 陪审团流程（Jury Flow）

你是一名资深产品设计师兼前端工程师。请为 **Council Chamber** 设计并实现「陪审团流程」界面的高保真原型。

产出一个**单文件 HTML**（内联全部 CSS/JS，不引用任何外部资源）。

## 这一屏在回答什么

两个候选方案需要反复辩论、反复投票。这一屏替用户回答：**这场审议为什么停在这里，以及谁被什么说服了。**

## 产品背景：一个被修好的死循环

原来的陪审团流程是「**循环到全票统一**」。这条规则没有上界——只要有一个真心不同意的人，它就永远不结束，实际能用的出口只有两个：拖到用户放弃，或者悄悄把异议丢掉。

现在改成按**加权计票**收束：

```
某选项 W_option ≥ (2/3) × W_total  → 达成共识，下一条直接是主持人总结
轮次预算用尽仍无人越线            → 如实报告分裂，不再开一轮
```

**这个改动是整个产品最重要的一次修正，界面必须把它讲清楚。** 用户要能看出"这轮为什么停了"或者"为什么还没停"。

## 主持人状态机（固定，不可乱序）

```
opening → host-vote-1 → host-r1-start → 陪审发言…
        → host-vote-2 → host-r2-start → 陪审发言…
        → …
        → host-vote-N → host-final
```

规则：

- 主持人 turn 是控制 turn，直接追加，不走"思考窗口"。
- 投票轮通过 `afterTurnId` 挂在某条 `host-vote-*` 上。**陪审员发言永远不能触发投票、公布票数或宣布结论。**
- `host-rN-start` 到下一个 `host-vote-(N+1)` 之间只能出现陪审员发言。
- 某轮越线之后，下一条必须是 `host-final`，不再插入陪审发言。
- 主持人开场固定格式：`大家好，本次会议的主题是：<议题>。`
- 主持人可以控场，但不能把后台流程念成台词（禁止"现在进入下一轮""会议状态更新"这类元叙事）。

## 必须可见的信息（按优先级）

1. **现在处于状态机的哪一节点**，以及下一步是什么。
2. **每轮的加权计票结果**，以及离阈值还差多少。
3. **立场迁移**——谁在第几轮从 A 换到了 B，因为哪条发言。这是审议的产物，比最终票数更有价值。
4. **轮次预算还剩几轮**。
5. 两个候选方案各自的最强论点。

## 视觉风格要点

- **轮次进度用顶部一排分段细条**（高 3–4px，段间 4px 间隙，全圆角）。当前段用 `--ink`，已完成段用 `--muted`，未开始段用 `--line`。不加数字标签，靠位置和一行小字说明。
- **每轮计票沿用 04 的扁平条 + 阈值刻线**，阈值线始终是该区域对比度最高的元素。
- **立场迁移用细带**（桑基式，2–4px 宽，低明度填充 + 轻微透明），不用箭头、不用连线标签。
- **主持人 turn 与陪审发言靠字重和留白区分，不靠背景色块**：主持人 turn 缩进为居中的一行小字 + 上下各 24 留白 + 上下发丝线，读起来像流程刻度而不是一个人在说话。
- **状态机节点图**用小圆点 + 细连线，当前节点填充，其余描边。24×24 网格内的线性图标风格。
- A/B 两面除颜色外用字母标记区分，字母做进 pill chip。
- 桌面端居中定宽收口。

**只借视觉不借功能**：不要"谁说服了最多人"排行榜，不要给发言点赞，不要把少数派折叠。不要出现 story / feed 这类 IG 的功能概念，也不要它的品牌元素。

## Design token

```css
/* 结构：近纯黑逐级抬升，层级主要靠留白与发丝线，不靠背景色差堆叠 */
--page:#07080a;      /* 底 */
--surface:#111319;   /* 抬升一层 */
--surface-2:#16181f; /* 抬升两层，极少用 */
--line:rgba(255,255,255,.13);        /* 发丝线，默认分隔 */
--line-strong:rgba(255,255,255,.24);

/* 文字三级，靠明度拉层级 */
--ink:#f8fafc; --muted:#9aa3af; --faint:rgba(154,163,175,.62);

/* 圆角：容器 12 / 输入框 8 / 按钮与 chip 全圆 */
--radius:12px; --radius-sm:8px; --radius-pill:999px;

--protocol:#C5F23F;  /* 这一屏 = 阈值刻线、1.5× 徽章、当前节点标记、焦点环 */
--side-a:#ef0000;    /* A 面 */
--side-b:#31ff68;    /* B 面 */
```

字体：全站 `-apple-system, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif`，
层级靠字重（600 / 400）与明度，不靠换字体。技术标识（`engineering-sre`、`STANCE`）用等宽。
像素字 `"Press Start 2P"` 只保留在计数与轮次编号，中文正文与标题绝不使用。

A / B 两面除颜色外必须有**形状或字母**区分。

## 真实数据

议题：**「我们该不该把 agent 框架开源」**

- **A** 开源协议层，闭源资产层 —— *协议与人格契约开源，美术资产与内部路由保持闭源*
- **B** 整体闭源 —— *全部保持闭源，只对外发布二进制与文档*

轮次预算 3 轮。**本场第 1 轮就越线**（`3.75 ≥ 3.67`），所以流程是：

```
opening → host-vote-1 →（越线）→ host-final
```

第 1 轮计票：

```json
{
  "id": "vote-1", "label": "第1轮投票", "afterTurnId": "host-vote-1",
  "counts": { "a": 4, "b": 1, "z": 5 },
  "voterCount": 10,
  "tally": {
    "options": { "开源协议层": 3.75, "整体闭源": 0.75 },
    "wTotal": 5.5, "threshold": 3.67,
    "domainWeightSeat": "compliance-auditor",
    "consensusReached": true
  },
  "stances": [
    { "roleId": "compliance-auditor", "name": "合规审计师", "stance": "A", "confidence": "high", "dealbreaker": false, "voteWeight": 1.5 },
    { "roleId": "council-taleb", "name": "塔勒布", "stance": "A", "confidence": "high", "dealbreaker": true, "voteWeight": 1.0 },
    { "roleId": "engineering-sre", "name": "SRE工程师", "stance": "A", "confidence": "med", "dealbreaker": false, "voteWeight": 0.75 },
    { "roleId": "agents-orchestrator", "name": "智体编排师", "stance": "A", "confidence": "low", "dealbreaker": false, "voteWeight": 0.5 },
    { "roleId": "specialized-workflow-architect", "name": "流程架构师", "stance": "B", "confidence": "med", "dealbreaker": false, "voteWeight": 0.75 },
    { "roleId": "engineering-ai-engineer", "name": "AI工程师", "stance": "abstain", "ambientState": "zzz" },
    { "roleId": "engineering-backend-architect", "name": "后端架构师", "stance": "A", "confidence": "low", "ambientState": "nod", "note": "跟随显式正式多数" },
    { "roleId": "engineering-senior-developer", "name": "资深开发者", "stance": "abstain", "ambientState": "thinking" },
    { "roleId": "testing-reality-checker", "name": "现实核查员", "stance": "abstain", "ambientState": "reserve" },
    { "roleId": "product-manager", "name": "产品经理", "stance": "abstain" }
  ]
}
```

主持人 turn 原文：

- `host-vote-1`：现在开始第 1 轮投票。请各位给出立场、置信度，以及这是否是你眼中的不可接受项。
- `host-final`：加权计票 3.75 已越过 3.67 的阈值，共识成立，本轮不再进入下一轮发言。少数派意见保留在纪要里：整体闭源一方担心资产层边界会被逐步侵蚀。

**立场迁移的样例**（第 1 轮就结束了，所以再造一个两轮的历史用于演示迁移视图——这是唯一允许扩展的数据，且必须标注为"演示态"）：

```
第1轮  A:2.5  B:2.25  弃权 0.75   → 均未越 3.67，继续
第2轮  A:3.75 B:0.75  弃权 1.0    → A 越线，结束
迁移：engineering-sre 从 B → A（被 compliance-auditor 的"许可链是持续核对而非一次性"说服）
     agents-orchestrator 从 弃权 → A（低置信）
```

## 状态矩阵

| 状态 | 表现 |
| :--- | :--- |
| 开场（`opening`） | 两个方案并列展示，还没有任何票；阈值线**已经画出来** |
| 投票中 | 席位逐个落位，条形增长，剩余未投席位明确可见 |
| 某轮未越线 | 明确显示"距阈值还差 X"，并说明下一步是 `host-rN-start` 引导发言 |
| 某轮越线 | 状态机直接跳到 `host-final`；界面要说明"不再进入下一轮"**并给出原因** |
| **轮次预算用尽仍分裂** | 顶部「未达成共识 — 分歧原样交回」；两方案最强论点并列；**不显示领先者**；给出"这需要你来决定"的明确交接 |
| 有 dealbreaker | 无论输赢都显著标记，并注明已进入少数派报告 |
| 立场迁移视图 | 桑基细带；未迁移的席位也要显示（保持不变本身是信息） |
| 演示态数据 | 明确标注"演示"，不与真实第 1 轮混淆 |

## 交互

- 轮次进度条可点，跳到任一轮的完整计票与发言。
- 立场迁移的带子可点 → 定位到促成迁移的那条发言。
- 状态机节点图可折叠；当前节点始终高亮。
- "按权重 / 按人头"切换，展示两者结论差异。
- 全部可 Tab；焦点环 2px `--protocol`。

## 硬约束

1. 单文件 HTML，内联全部资源。
2. 深色默认，同时实现浅色模式。
3. 页面本体不横向滚动，375px 宽仍可用。
4. 真实数据用上面给的；演示态数据必须显式标注。
5. 界面文案中文，`host-vote-1` / `afterTurnId` / `STANCE` 等技术标识保持英文。
6. 阈值线在每一轮都必须画出来，且从投票开始就在。
7. A/B 不能只靠颜色区分。
8. 实现 `prefers-reduced-motion`（关掉桑基流动动画后，迁移关系仍要能读）。
9. 不要排行榜、不要点赞、不要折叠少数派。
10. **只借视觉不借功能**：不得出现 IG 的功能概念（story / feed / explore / profile / archive / highlights）或社交功能元素（点赞、粉丝、follow、分享、表情反应、热门排序），也不得出现 Instagram 的 logo、官方渐变或字样。
11. **表面保持平**：不用卡片框与阴影，分隔靠留白与发丝线；桌面端内容列居中定宽 600–640px，不铺满屏宽。

## 验收

- [ ] 能不能在 3 秒内看出「这场审议停在哪、为什么停」
- [ ] 越线那一刻，界面有没有解释「所以不再进入下一轮」
- [ ] 「轮次用尽仍分裂」态里，有没有不小心暗示某方领先
- [ ] 立场迁移能不能看出「谁被哪句话说服」
- [ ] 陪审员发言在视觉上是否明确不同于主持人控场 turn
- [ ] 弃权席位（5 席）对分母的贡献是否可查
- [ ] 关掉动效后，迁移关系是否仍然可读
- [ ] 表面是平的：没有卡片框、没有阴影；桌面端内容列居中定宽，没有铺满屏宽
- [ ] 头像正圆，环与头像之间留了 2px 间隙
- [ ] 全篇没有 IG 的功能概念（story / feed / profile / archive）与社交元素（点赞 / 粉丝 / follow / 热门排序）

---

# 06 · 裁决书（Verdict）

你是一名资深产品设计师兼前端工程师。请为 **Council Chamber** 设计并实现「裁决书」界面的高保真原型。

产出一个**单文件 HTML**（内联全部 CSS/JS，不引用任何外部资源）。

## 这一屏在回答什么

会议结束了。这一屏是用户会保存、会转发、会在三个月后回来重读的东西。它替用户回答：**我现在该做什么，以及我还不知道什么。**

## 这一屏最重要的设计判断

**未解决问题必须排在推荐结论之上。**

这不是版式偏好，是协议本身的要求：裁决书要「lead with what the council does NOT know」。

产品直觉会让你把结论卡片置顶——**这里必须反过来**。一份把未解决问题折叠进「更多」的裁决书，会让用户以为议会比它实际更有把握，而那正是这套流程花三轮辩论去避免的事。

如果你只从这份 prompt 里记住一句话：**这份文档的顶部是"我们不知道什么"，不是"我们建议什么"。**

## 必须可见的信息（严格按此顺序）

1. **未解决问题**——议会讨论完仍未解决的
2. **推荐 + 可接受的妥协**——推荐是什么，代价是什么（明确写出放弃了什么）
3. **Kill criteria**——出现什么就该推翻这个决定
4. **下一步具体动作**——一条，可执行，有动词有产物有日期
5. **少数派报告**——含 dealbreaker，**不可折叠**
6. **加权计票**——含阈值（详见 `04-tally.md`）
7. **认知多样性评分卡**——席位构成、方法分布、证据构成
8. **推荐执行者**——领域席 + 边界（详见 `08-ledger.md`）
9. **Outcome ledger**——预测、负责人、复查日期、翻盘证据

## 视觉风格要点

这是长文阅读界面，IG 的视觉手法在这里用得最克制——**克制本身就是这一屏的风格**。

- **单列定宽 600–640px 居中**，两侧大量留白。
- **章节之间靠大留白分隔（32–40），不用卡片框、不用背景色块、不用分割线堆叠。** 需要强分隔时才用一条发丝线。
- **顶部的未解决问题是全页唯一的强调块**：稍高的对比度 + 左侧 2px `--protocol` 竖条，其余章节一律平铺。整份文档只允许这一处抢视线。
- **章节标题 16–18/600**，正文 14/400 行高 1.6，元信息 12/`--faint`。层级全靠字重与明度。
- **席位贡献行**：正圆小头像（28px）+ 名字 14/600 + 一句洞察 14/400，行间发丝线。
- **多样性评分卡做成三栏并排的数字行**（数字 18/600 在上，标签 12/`--muted` 在下），不加边框不加背景。
- **少数派与 dealbreaker 用左侧 2px 竖条 + 略微抬升的背景**标出，但不折叠、不加图标警示框。
- 打印样式：浅底、去交互元素、保留全部内容与顺序。

**只借视觉不借功能**：不要分享到社交按钮，不要点赞，不要把结论做成可炫耀的成就卡片。这是决策文档不是社交内容。不要出现 post / story 这类 IG 的功能概念，也不要它的品牌元素。

## Design token

```css
/* 结构：近纯黑逐级抬升，层级主要靠留白与发丝线，不靠背景色差堆叠 */
--page:#07080a;      /* 底 */
--surface:#111319;   /* 抬升一层 */
--surface-2:#16181f; /* 抬升两层，极少用 */
--line:rgba(255,255,255,.13);        /* 发丝线，默认分隔 */
--line-strong:rgba(255,255,255,.24);

/* 文字三级，靠明度拉层级 */
--ink:#f8fafc; --muted:#9aa3af; --faint:rgba(154,163,175,.62);

/* 圆角：容器 12 / 输入框 8 / 按钮与 chip 全圆 */
--radius:12px; --radius-sm:8px; --radius-pill:999px;

--protocol:#C5F23F;  /* 这一屏 = 阈值刻线、1.5× 徽章、ledger 状态点、未解决问题竖条、焦点环 */
--pass:#34d399; --warn:#fbbf24; --deny:#ef0000;
```

字体：全站 `-apple-system, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif`，
层级靠字重（600 / 400）与明度，不靠换字体。技术标识（`engineering-sre`、`STANCE`）用等宽。
像素字 `"Press Start 2P"` 只保留在计数与轮次编号，中文正文与标题绝不使用。

正文用 `PingFang SC / Microsoft YaHei`，**不用像素字**。这是要被连续阅读的文档。

## 真实数据

议题：**「我们该不该把 agent 框架开源」**　　panel：塔勒布（透镜）、SRE工程师、合规审计师（1.5× 权重席）、智体编排师、流程架构师 + 5 个氛围席

```json
{
  "unresolvedQuestions": [
    "资产层边界由谁在每次发布前复核，尚未指定负责人"
  ],
  "consensus": [
    "开源协议层与人格契约，资产层与内部路由保持闭源",
    "许可可追溯与对外响应边界并列为开源前置验收条件"
  ],
  "acceptableCompromises": [
    "放弃资产层带来的潜在社区贡献，换取合规边界的确定性",
    "接受第一季度运维投入上升，换取对外响应承诺的可信度"
  ],
  "killCriteria": [
    "出现无法解决的上游许可冲突",
    "社区 issue 连续两个月侵占生产错误预算"
  ],
  "concreteNextStep": "由合规审计师在 2026-08-10 前产出许可核对表与 NOTICE 文件",
  "minorityReport": [
    "流程架构师坚持整体闭源：担心协议层开源后资产层边界被逐步侵蚀，且该侵蚀不可逆"
  ],
  "dealbreakers": [
    { "seat": "council-taleb", "name": "塔勒布",
      "claim": "中间地带（部分开源、边界模糊）是主动有害，不只是次优——它同时拿不到社区收益又扛下全部合规尾部" }
  ],
  "nextActions": [
    "补齐上游许可链与 NOTICE 随发行版分发",
    "把对外 issue 响应目标写进 SLO 并公布不支持边界"
  ],
  "implementationPlan": [
    { "id": "P0-1", "title": "许可链与署名保全", "owner": "compliance-auditor",
      "deliverable": "NOTICE 文件 + 上游 repo/commit 可追溯记录",
      "acceptance": "任意再分发路径都能还原原始署名",
      "riskBoundary": "不改写上游 LICENSE，不移除来源字段" },
    { "id": "P0-2", "title": "对外响应边界", "owner": "engineering-sre",
      "deliverable": "公开 SLO 与不支持范围声明",
      "acceptance": "社区 issue 不消耗生产错误预算",
      "riskBoundary": "不承诺任何未纳入 SLO 的响应时间" }
  ],
  "tally": {
    "options": { "开源协议层": 3.75, "整体闭源": 0.75 },
    "wTotal": 5.5, "threshold": 3.67,
    "domainWeightSeat": "compliance-auditor", "consensusReached": true
  },
  "diversityScorecard": {
    "seatMix": "1 lens / 4 domain / 5 ambient",
    "methodSpread": "5 种（tail-stress-testing / error-budget-accounting / regulatory-boundary-check / process-state-machine-mapping / structural-decomposition），无碰撞",
    "evidenceMix": { "strategic": 1, "empirical": 1, "ethical": 2, "mechanistic": 1, "heuristic": 0 },
    "perspectiveSpread": 4,
    "providerSpread": 1,
    "convergenceRisk": "Medium — 单 provider，且 heuristic 类主张为 0"
  },
  "keyInsights": [
    { "seat": "塔勒布", "text": "开源属 Extremistan：下行无界，中间地带是最差位置" },
    { "seat": "SRE工程师", "text": "开源等于把 issue 流量接到没有 SLO 的入口上" },
    { "seat": "合规审计师", "text": "边界在上游许可，不在我们的意愿" }
  ],
  "outcomeLedger": {
    "prediction": "3 个月内外部贡献 PR ≥ 5，且无上游许可纠纷",
    "owner": "product-manager",
    "reviewDate": "2026-10-27",
    "flipEvidence": "出现上游许可冲突，或 3 个月零外部贡献",
    "result": "pending"
  }
}
```

## 状态矩阵

| 状态 | 表现 |
| :--- | :--- |
| 达成共识（本场） | 完整裁决书；顶部仍是未解决问题 |
| **未达成共识** | 「推荐」一节替换为并列的两个选项 + 各自最强论点 + 「这需要你来决定」；**不要给出一个假的推荐** |
| 无未解决问题 | 显式写「无未解决问题」并说明这本身值得怀疑——三轮辩论后一个未解决都没有，通常意味着盲评或质询没起作用 |
| 无少数派 | 同上，显式写出并提示这可能是趋同风险信号 |
| 有 dealbreaker | 独立卡片，与少数派报告并列，**通过时也必须显示** |
| 推理单一化 | 某类证据 > 80% 或某类为 0 时，评分卡给出警示态 |
| 单 provider | `providerSpread: 1` 时明确标注"全部席位跑在同一模型家族上，多样性来自人格不来自模型" |
| ledger 待复查 | 状态点用 `--protocol`；显示距复查日还有多久 |
| 打印 / 导出 | 提供打印样式（`@media print`）：浅底、去掉交互元素、保留全部内容与顺序 |

## 交互

- 每个席位的关键洞察可点 → 展开他在会上的完整发言。
- 计票条可展开为完整的每席立场表。
- 「复制为纯文本」——导出的顺序必须与页面一致（未解决问题在前）。
- 打印友好。
- 全部可 Tab；焦点环 2px `--protocol`。

## 硬约束

1. 单文件 HTML，内联全部资源。
2. 深色默认，同时实现浅色模式与打印样式。
3. 页面本体不横向滚动，375px 宽仍可读。
4. 用上面的真实数据，不要编造。
5. 界面文案中文，`kill criteria`、`P0-1`、`STANCE` 等技术标识保持英文。
6. **未解决问题必须在推荐结论之上**——这条违反了整屏就失败。
7. **少数派报告与 dealbreaker 不可折叠、不可默认收起。**
8. 阈值线必须画出来。
9. 实现 `prefers-reduced-motion`。
10. 不要分享按钮、点赞、成就式卡片。
11. **只借视觉不借功能**：不得出现 IG 的功能概念（story / feed / explore / profile / archive / highlights）或社交功能元素（点赞、粉丝、follow、分享、表情反应、热门排序），也不得出现 Instagram 的 logo、官方渐变或字样。
12. **表面保持平**：不用卡片框与阴影，分隔靠留白与发丝线；桌面端内容列居中定宽 600–640px，不铺满屏宽。

## 验收

- [ ] 打开页面第一眼看到的，是「议会不知道什么」还是「议会建议什么」——**如果是后者，这一屏失败**
- [ ] 少数派报告和 dealbreaker 是不是默认全展开
- [ ] 「可接受的妥协」有没有真的写出放弃了什么（而不是空泛的好话）
- [ ] 下一步动作是不是一条、可执行、有动词有产物有日期
- [ ] 多样性评分卡能不能暴露问题（本场 heuristic 为 0、单 provider）
- [ ] 复制出的纯文本顺序和页面一致吗
- [ ] 打印出来还能读吗
- [ ] 「未达成共识」态里有没有偷偷给出一个假推荐
- [ ] 表面是平的：没有卡片框、没有阴影；桌面端内容列居中定宽，没有铺满屏宽
- [ ] 头像正圆，环与头像之间留了 2px 间隙
- [ ] 全篇没有 IG 的功能概念（story / feed / profile / archive）与社交元素（点赞 / 粉丝 / follow / 热门排序）

---

# 07 · 花名册与席位档案（Roster & Dossier）

你是一名资深产品设计师兼前端工程师。请为 **Council Chamber** 设计并实现「花名册」与「席位档案」两个界面的高保真原型。

产出一个**单文件 HTML**（内联全部 CSS/JS，不引用任何外部资源），两个界面可在同一文件内切换。

## 这两屏在回答什么

- **花名册**：278 个席位里，**谁能帮我这个忙？**
- **席位档案**：这一席**凭什么**、他记得什么、他跟谁对立？

## 产品背景

278 席分两类：

- **认知透镜席 18 个**：提供*怎么想*。有接地协议、显式推理方法、公开承认的盲区。
- **领域专家席 260 个**：提供*懂什么*。某学科内部的实操判断。

四个用于组织这 278 席的维度：

| 维度 | 含义 |
| :--- | :--- |
| `reasoningMethod`（47 种） | 席位的**认知指纹**。同一场会议里两席不能共用同一种方法 |
| `tensionAxis`（8 条） | 这一席站在哪条分歧轴的哪一端 |
| `polarity`（一句话） | 这一席一贯主张什么，比职位名更能说明他会怎么发言 |
| `polarityPairs` | 谁是他的对手。极性对不能路由到同一个 provider |

**每席都有人格记忆**：`profile.md`（稳定身份）、`knowledge.md`（长期专业资料）、`memory.md`（近期原始记忆，上限 12 条）、`memory_summary.md`（压缩摘要，上限 24 条要点）。记忆是**判断依据**，不是台词库——它改变一席怎么判断，不会被整句引用进发言。

## 必须可见的信息

**花名册**
1. 两类席位一眼可分
2. 四维筛选，且**筛选器要按真实分布设计**（见下）
3. 每席的 `polarity` 一句话（比职位名有用得多）
4. 已有记忆的席位 vs 从未上过场的席位
5. 命中数（"42 / 278"）

**席位档案**
1. `polarity` 一句话——放在最显眼处，这是他的 bio
2. `reasoningMethod` + `tensionAxis`
3. 极性对（谁是他的对手）
4. 压缩记忆摘要——他从过往会议里留下了什么
5. 历史发言
6. 出席场次、被采纳次数

## 视觉风格要点

**花名册**

- **紧凑网格，卡片无边框无阴影**：正圆头像（56–64px，环 2px 且留 2px 间隙）+ 名字 14/600 + 方法标签 12/等宽/`--muted`，格子之间靠留白分隔。
- **筛选器是吸顶的横向滚动 pill chip 行**，选中填充、未选中描边，右侧跟一行小字命中数（`42 / 278`）。
- 桌面端网格整体居中收口，不铺满屏宽；列数随宽度变化但单元格尺寸恒定。

**席位档案**

- **单列定宽 600–640px 居中**，与花名册用同一套留白节奏。
- **顶部身份区**：大号正圆头像（96px）居左或居中，右侧/下方是名字 18/600、职位 14/`--muted`、`polarity` 一句话 16/400——`polarity` 是这一区视觉权重第二高的元素，仅次于头像。
- **统计做成三栏并排数字行**（数字 18/600 在上、标签 12/`--muted` 在下），无边框无背景。
- **压缩记忆做成横向滚动的圆形条目**：正圆缩略 + 下方两行截断标题，与头像区共用圆形语言。
- **对手（极性对）区块**用**方形头像 + 对向箭头图标**，刻意区别于圆形头像语言——这些不是同类关系，视觉上就不该长得像联系人列表。
- **接地协议与盲区**用长文排版，章节间大留白，盲区区块加左侧 2px 竖条。
- 图标线性描边 1.5–2px、24×24，仅激活态填充。

**只借视觉不借功能**：不要粉丝数、follow 按钮、"最受欢迎席位"、按出场次数排名。一席被请得多不代表他判断得好。不要出现 profile / explore / highlights 这类 IG 的功能概念，也不要它的品牌元素。

## Design token

```css
/* 结构：近纯黑逐级抬升，层级主要靠留白与发丝线，不靠背景色差堆叠 */
--page:#07080a;      /* 底 */
--surface:#111319;   /* 抬升一层 */
--surface-2:#16181f; /* 抬升两层，极少用 */
--line:rgba(255,255,255,.13);        /* 发丝线，默认分隔 */
--line-strong:rgba(255,255,255,.24);

/* 文字三级，靠明度拉层级 */
--ink:#f8fafc; --muted:#9aa3af; --faint:rgba(154,163,175,.62);

/* 圆角：容器 12 / 输入框 8 / 按钮与 chip 全圆 */
--radius:12px; --radius-sm:8px; --radius-pill:999px;

--protocol:#C5F23F;  /* 这两屏 = 透镜席环、1.5× 徽章、焦点环 */
--pass:#34d399; --warn:#fbbf24;
```

字体：全站 `-apple-system, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif`，
层级靠字重（600 / 400）与明度，不靠换字体。技术标识（`engineering-sre`、`STANCE`）用等宽。
像素字 `"Press Start 2P"` 只保留在计数与轮次编号，中文正文与标题绝不使用。

## 真实数据

**规模与分布（筛选器必须按这个真实比例设计）**

- 278 席 = 18 透镜 + 260 领域；47 种方法；60 对极性对（15 对跨库）；8 条张力轴；14 个 division

张力轴（**极不均匀，这是设计约束**）：

| 张力轴 | 席位数 |
| :--- | ---: |
| `expressive-vs-systematic` | 124 |
| `growth-vs-trust` | 49 |
| `ship-vs-harden` | 42 |
| `structure-vs-emergence` | 28 |
| `speed-vs-evidence` | 19 |
| `capability-vs-safety` | 9 |
| `spend-vs-margin` | 6 |
| `certainty-vs-tail` | **1** |

division：marketing 51、engineering 45、specialized 43、game-development 32、design 24、testing 11、sales 8、support 8、finance 7、paid-media 7、project-management 7、product 6、spatial-computing 6、academic 5

方法（前 10）：`interaction-flow-mapping` 30、`user-perception-modeling` 28、`process-state-machine-mapping` 23、`visual-identity-consistency` 21、`regulatory-boundary-check` 17、`adversarial-case-generation` 14、`motion-continuity-design` 13、`narrative-framing` 13、`structural-decomposition` 12、`funnel-experiment-design` 11

**一个筛选器的真实难题**：`certainty-vs-tail` 只有塔勒布 1 席，`expressive-vs-systematic` 有 124 席。等宽 tab 会让前者小到点不中、后者的结果页无法浏览。这个不均匀性必须被设计处理，不能假装不存在。

**档案页主角：塔勒布**

```json
{
  "id": "council-taleb", "seatClass": "lens",
  "name": "Nassim Taleb", "displayNameZh": "塔勒布",
  "domain": "Antifragility & tail risk",
  "reasoningMethod": "tail-stress-testing",
  "tensionAxis": "certainty-vs-tail",
  "polarity": "Design for the tail, not the average",
  "polarityPairs": ["council-karpathy", "engineering-sre", "marketing-growth-hacker"],
  "modelTier": "high",
  "promptPath": "agents/council-taleb.md",
  "memoryPath": "memory/personas/lens/council-taleb"
}
```

接地协议（来自他的 seat 文件，档案页应展示）：

- **指明暴露**：每个脆弱性主张必须点名具体的下行场景。"这很脆"之后必须跟"因为如果 X 发生，后果是 Y"。抽象的脆弱性警告是噪音。
- **检查域依赖**：尾部风险推理适用于 Extremistan（金融、技术、疫情这类可扩展、肥尾领域），不适用于 Mediocristan（身高体重这类有界、瘦尾领域）。
- **每次分析最多 1 个比喻**："skin in the game"、"Lindy effect"、"barbell" —— 挑最相关的一个用透，串catchphrase 不是分析。

公开承认的盲区（**档案页必须展示，这是这个产品的诚实之处**）：

> 尾部风险警觉会让人无法行动。大多数决定发生在 Mediocristan，普通统计就够用。Torvalds 说得对：发布不完美的代码比完美的风险分析教会你更多。Karpathy 说得对：经验迭代能揭示纯理论看不到的东西。对模型的不信任本身也会变成一个模型——同样僵硬。

对比档案（切换用）：

```json
[
  { "id": "engineering-sre", "displayNameZh": "SRE工程师", "seatClass": "domain",
    "division": "engineering", "emoji": "🛡️", "color": "#e63946",
    "reasoningMethod": "error-budget-accounting", "tensionAxis": "ship-vs-harden",
    "polarity": "Reliability is a budget, not a wish",
    "polarityPairs": ["marketing-growth-hacker", "product-sprint-prioritizer", "installer-packaging-engineer", "council-taleb"],
    "modelTier": "mid" },
  { "id": "compliance-auditor", "displayNameZh": "合规审计师", "seatClass": "domain",
    "division": "specialized", "emoji": "📋", "color": "orange",
    "reasoningMethod": "regulatory-boundary-check", "tensionAxis": "growth-vs-trust",
    "polarity": "Where does this stop being allowed?",
    "polarityPairs": ["marketing-growth-hacker", "browser-automation-builder", "council-machiavelli"],
    "modelTier": "mid" }
]
```

**跨库极性对**（合并后才存在，值得在档案页显式呈现）：`council-taleb ↔ engineering-sre`、`council-taleb ↔ marketing-growth-hacker`、`council-machiavelli ↔ compliance-auditor`、`council-rams ↔ engineering-frontend-developer`、`council-socrates ↔ product-manager`、`council-torvalds ↔ design-system-architect`、`council-munger ↔ finance-financial-analyst`、`council-sutskever ↔ engineering-ai-engineer`、`council-karpathy ↔ specialized-model-qa`、`council-meadows ↔ product-sprint-prioritizer`。

**塔勒布的压缩记忆样例**（做 highlights 用）：

```json
[
  { "date": "2026-07-27", "topic": "agent 框架开源",
    "summary": "开源属 Extremistan，中间地带最差；主张 barbell：协议层全开、资产层全闭",
    "stance": "开源协议层", "dealbreaker": true },
  { "date": "2026-07-27", "topic": "裁决复查",
    "summary": "revised — 外部 PR 达标但许可条款需收紧到 MIT + NOTICE",
    "fromLedger": true }
]
```

注意第二条来自 outcome ledger 的复查——**裁决被复查后，结果会写回参与席位的记忆**。档案页要能区分"会上说的"和"事后被验证/推翻的"。

## 状态矩阵

| 状态 | 表现 |
| :--- | :--- |
| 花名册默认 | 278 席全量，虚拟滚动或分页；显示"278 / 278" |
| 筛选中 | 命中数实时更新；已选筛选条件可单独移除 |
| 筛选结果为 1 | （如 `certainty-vs-tail`）不要显示成"结果很少"的空虚感，1 席就是正确答案 |
| 筛选无结果 | 说明当前组合，给一键清除，并提示最接近的可用组合 |
| 席位从未上场 | 档案页 highlights 区为空态：「尚未参加过会议」，不要伪造统计 |
| 席位有记忆 | highlights 横排；`memory.md` 满 12 条时提示"待压缩" |
| 记忆含 ledger 复查 | 该条 highlight 带 `--protocol` 状态点，明确标注"来自裁决复查" |
| 透镜席档案 | 展示接地协议 + 盲区（领域席没有这两节，不要伪造） |
| 领域席档案 | 展示 division、交付物取向；标注"源角色卡为第三方导入，不可编辑" |

## 交互

- 花名册 ↔ 档案页双向跳转，保留筛选状态。
- 档案页的极性对可点 → 跳到对手档案，并高亮两人的 `tensionAxis` 对立关系。
- 筛选器多选；`tensionAxis` 用可视化的双端轴而不是普通下拉（8 条轴，每条有两端）。
- highlights 可点展开完整记忆条目。
- 支持"加入当前 panel"（连到组盘界面）。
- 全部可 Tab；焦点环 2px `--protocol`。

## 硬约束

1. 单文件 HTML，内联全部资源。
2. 深色默认，同时实现浅色模式。
3. 页面本体不横向滚动，375px 宽仍可用。
4. 278 席要真的渲染 278 个（可用生成的占位席位补足，但**已给出的真实席位必须用真实数据**，且生成的席位要遵守真实的 division / 方法分布）。
5. 界面文案中文，id 与方法名保持英文等宽。
6. 极性对在视觉上必须明确区别于社交关注关系。
7. 实现 `prefers-reduced-motion`。
8. 不要粉丝数、follow、人气排名。
9. **只借视觉不借功能**：不得出现 IG 的功能概念（story / feed / explore / profile / archive / highlights）或社交功能元素（点赞、粉丝、follow、分享、表情反应、热门排序），也不得出现 Instagram 的 logo、官方渐变或字样。
10. **表面保持平**：不用卡片框与阴影，分隔靠留白与发丝线；桌面端内容列居中定宽 600–640px，不铺满屏宽。

## 验收

- [ ] 278 席在真实分布下是否还好筛（重点看 1 席的 `certainty-vs-tail` 和 124 席的 `expressive-vs-systematic`）
- [ ] 能不能在 3 秒内从档案页看出「这一席会怎么发言」
- [ ] `polarity` 一句话是不是比职位名更显眼
- [ ] 透镜席的**盲区**有没有被展示出来（这是产品诚实性的体现，藏起来就失败）
- [ ] 极性对看起来像不像"被安排来反对他的人"，而不是好友列表
- [ ] 从 ledger 复查写回的记忆，能不能和会上发言区分开
- [ ] 从未上场的席位，有没有被伪造统计
- [ ] 表面是平的：没有卡片框、没有阴影；桌面端内容列居中定宽，没有铺满屏宽
- [ ] 头像正圆，环与头像之间留了 2px 间隙
- [ ] 全篇没有 IG 的功能概念（story / feed / profile / archive）与社交元素（点赞 / 粉丝 / follow / 热门排序）

---

# 08 · 结果台账与执行落地（Ledger & Execution）

你是一名资深产品设计师兼前端工程师。请为 **Council Chamber** 设计并实现「结果台账」与「执行落地」两个界面的高保真原型。

产出一个**单文件 HTML**（内联全部 CSS/JS，不引用任何外部资源），两个界面可在同一文件内切换。

## 这两屏在回答什么

- **台账**：**上次那个决定，后来对了吗？**
- **执行落地**：裁决产出的活，**谁在干、干到哪了、边界在哪？**

## 产品背景

### 台账（Outcome Ledger）

一个没人回头看的裁决只是个故事，不是决定。

台账在**做决定的那一刻**记下四件事，此时结果还不知道，所以事后诸葛无法篡改它们：

| 字段 | 含义 |
| :--- | :--- |
| `prediction` | 如果这个建议是对的，三个月后应该能观察到什么 |
| `owner` | 谁负责复查 |
| `reviewDate` | 什么时候复查 |
| `flipEvidence` | 出现什么就说明这个建议错了 |

到期复查时标记结果：`confirmed` 成立 / `revised` 修正 / `reversed` 推翻 / `inconclusive` 无定论。**复查结果会写回每个参会席位的记忆**，让同一批席位把这件事带进下一场会议，而不是每次都从零开始。

**绝不允许为了让台账好看而改写当初的预测。** 一份和事后结果一致的台账什么都测量不了。这句话要出现在界面上。

### 执行落地（STEP 9）

裁决停在"下一步动作"就把最难的部分留给了用户。执行落地把推荐执行者转成有边界的子任务：**owner / 交付物 / 输入 / 验收标准 / 风险边界**，路由到 260 个领域席。

两条硬约束，都是因为对应的失败太容易发生：

1. **不因为裁决推荐了执行者就自动开工。** 必须用户明确选择「1，直接主任务执行」或「2，拉起子 agent 分工执行」。
2. **没有工具或子 agent 真的做过，就不许声称完成。** 被推荐的席位是个推荐，不是一份完工报告。

## 必须可见的信息

**台账**
1. 到期待复查的（**最高优先级，这是台账唯一的行动号召**）
2. 每条的预测 vs 实际
3. 结果状态分布
4. 翻盘证据——出现什么就该推翻
5. 复查结果写回了哪些席位

**执行落地**
1. 每个子任务的 owner、交付物、验收标准、**风险边界**
2. 状态：进行中 / 已完成 / 阻塞
3. 阻塞项需要谁做什么决定
4. **哪些是真的被工具/agent 执行了，哪些只是被推荐** —— 这个区分是这一屏的核心诚实性

## 视觉风格要点

**台账**

- **倒序时间轴，条目无卡片框**：左侧一条 1px 发丝竖线，每条目挂一个 8px 状态圆点，右侧是内容。整页极平。
- **待复查条目是全页唯一的强调块**：状态点用 `--protocol` 实心 + 外圈光晕，其余状态点用描边或低明度填充。这是台账唯一的行动号召，靠对比度就足以让它跳出来。
- **预测 vs 实际用上下两栏对照**，中间一条发丝线。上栏（当时写的）整体降低不透明度到 ~0.72 并在右上角放一个 16px 线性锁图标——**降透明度 + 锁图标就是"不可编辑"的全部表达**，不要用禁用色或灰色输入框。
- 四种结果状态用**形状 + 文字**双编码：confirmed 实心圆、revised 半填充圆、reversed 空心方、inconclusive 空心圆虚线。
- 日期与 session id 用等宽 12/`--faint`。

**执行落地**

- **子任务列表无卡片框**，条目间发丝线分隔；标题 14/600，边界字段 14/400，标签用 pill chip。
- **"已执行" vs "仅被推荐"用两种截然不同的静止态**：已执行的 owner 显示正圆头像 + 实心状态点；仅被推荐的显示**虚线描边的空头像位** + 空心状态点 + 一行明说的文字。这个区分不能只靠文字或颜色。
- **未指派** owner 显示虚线圆位，绝不用占位头像假装有人。
- 阻塞项用左侧 2px `--warn` 竖条，不用警示框。
- 桌面端两个界面都居中定宽 600–640px。

**只借视觉不借功能**：不要成就徽章、连续正确天数、预测准确率排行。台账的价值在于**发现自己错了**，任何奖励"猜对"的机制都会让人不敢如实标记 `reversed`。不要出现 archive / saved / collections 这类 IG 的功能概念，也不要它的品牌元素。

## Design token

```css
/* 结构：近纯黑逐级抬升，层级主要靠留白与发丝线，不靠背景色差堆叠 */
--page:#07080a;      /* 底 */
--surface:#111319;   /* 抬升一层 */
--surface-2:#16181f; /* 抬升两层，极少用 */
--line:rgba(255,255,255,.13);        /* 发丝线，默认分隔 */
--line-strong:rgba(255,255,255,.24);

/* 文字三级，靠明度拉层级 */
--ink:#f8fafc; --muted:#9aa3af; --faint:rgba(154,163,175,.62);

/* 圆角：容器 12 / 输入框 8 / 按钮与 chip 全圆 */
--radius:12px; --radius-sm:8px; --radius-pill:999px;

--protocol:#C5F23F;  /* 这两屏 = ledger 状态点、待复查高亮、焦点环 */
--pass:#34d399;  /* confirmed */
--warn:#fbbf24;  /* revised */
--deny:#ef0000;  /* reversed */
--idle:#9aa3af;  /* inconclusive / pending */
```

字体：全站 `-apple-system, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif`，
层级靠字重（600 / 400）与明度，不靠换字体。技术标识（`engineering-sre`、`STANCE`）用等宽。
像素字 `"Press Start 2P"` 只保留在计数与轮次编号，中文正文与标题绝不使用。

四种结果状态必须**同时有形状和文字**，不能只靠颜色。

## 真实数据

**台账条目（当前，pending）**

```json
{
  "session": "meeting-20260727-184619-live",
  "opened": "2026-07-27",
  "problem": "我们该不该把 agent 框架开源",
  "recommendation": "开源协议层，闭源资产层",
  "prediction": "3 个月内外部贡献 PR ≥ 5，且无上游许可纠纷",
  "owner": "product-manager",
  "reviewDate": "2026-10-27",
  "flipEvidence": "出现上游许可冲突，或 3 个月零外部贡献",
  "panel": ["council-taleb", "engineering-sre", "compliance-auditor"],
  "result": "pending"
}
```

**历史条目（用于展示四种结果态，标注为演示数据）**

```json
[
  { "session": "meeting-20260612-101200-live", "problem": "是否为 chamber 模式默认开启盲评首轮",
    "prediction": "盲评后首轮观点重合度下降 30% 以上", "owner": "design-ux-researcher",
    "reviewDate": "2026-07-12", "result": "confirmed",
    "reviewNote": "重合度从 0.61 降到 0.38，盲评保留为 council/chamber 默认。",
    "memoryWritten": ["council-socrates", "design-ux-researcher", "product-manager"] },

  { "session": "meeting-20260530-143000-live", "problem": "陪审团是否保留「循环到全票统一」",
    "prediction": "多数会议 3 轮内达成全票", "owner": "specialized-workflow-architect",
    "reviewDate": "2026-06-30", "result": "reversed",
    "reviewNote": "12 场里 7 场超过 6 轮仍未统一，规则无上界。已改为加权计票 2/3 阈值收束。",
    "memoryWritten": ["specialized-workflow-architect", "council-torvalds", "testing-reality-checker"] },

  { "session": "meeting-20260505-090000-live", "problem": "260 个领域席是否需要全局唯一推理方法",
    "prediction": "可为 260 席各配唯一方法", "owner": "agents-orchestrator",
    "reviewDate": "2026-06-05", "result": "revised",
    "reviewNote": "全局唯一不可行也非必要，改为 panel-local 唯一，在组盘时校验。",
    "memoryWritten": ["agents-orchestrator", "council-ada"] },

  { "session": "meeting-20260418-160000-live", "problem": "是否引入第二个 provider 做极性对分离",
    "prediction": "分离后跨席观点重合度显著下降", "owner": "engineering-ai-engineer",
    "reviewDate": "2026-06-18", "result": "inconclusive",
    "reviewNote": "样本仅 3 场，差异未超噪声。延长观察至 10 场。",
    "memoryWritten": ["engineering-ai-engineer", "council-karpathy"] }
]
```

**执行落地子任务（来自本场裁决，真实数据）**

```json
[
  { "id": "P0-1", "title": "许可链与署名保全",
    "owner": "compliance-auditor", "ownerName": "合规审计师",
    "deliverable": "NOTICE 文件 + 上游 repo/commit 可追溯记录",
    "inputs": ["roster/roles_manifest.json 的 source_repo / source_commit", "上游仓库 LICENSE"],
    "acceptance": "任意再分发路径都能还原原始署名",
    "riskBoundary": "不改写上游 LICENSE，不移除来源字段",
    "status": "进行中", "executedBy": "compliance-auditor（子 agent）" },

  { "id": "P0-2", "title": "对外响应边界",
    "owner": "engineering-sre", "ownerName": "SRE工程师",
    "deliverable": "公开 SLO 与不支持范围声明",
    "inputs": ["当前生产 SLO", "近三个月 issue 量"],
    "acceptance": "社区 issue 不消耗生产错误预算",
    "riskBoundary": "不承诺任何未纳入 SLO 的响应时间",
    "status": "阻塞", "blocker": "需要产品经理确认「不支持范围」对外口径是否影响商务承诺",
    "executedBy": null },

  { "id": "P1-1", "title": "资产层边界复核人指派",
    "owner": null, "ownerName": null,
    "deliverable": "指定每次发布前的资产层边界复核负责人",
    "acceptance": "发布流程里有明确的复核签字环节",
    "riskBoundary": "—",
    "status": "未指派", "note": "来自裁决书的未解决问题，尚无 owner",
    "executedBy": null }
]
```

注意 `P0-2` 的 `executedBy` 为 `null` 且状态是「阻塞」，`P1-1` 完全没有 owner——**这两种"还没真的发生"的状态必须和"已执行"在视觉上截然不同。**

## 状态矩阵

| 状态 | 表现 |
| :--- | :--- |
| 台账为空 | 「还没有裁决被记入台账」，用环形席位图形，不要骨架屏 |
| **有到期待复查** | 顶部置顶提醒，`--protocol` 状态点；显示逾期天数。这是台账唯一的行动号召 |
| pending 未到期 | 显示"距复查还有 N 天" |
| 已复查 | 预测 vs 实际上下对照；**当时写的那一栏视觉上明确锁定**（灰化边框 + 锁图标 + tooltip「记录于做决定当时，不可修改」） |
| `reversed` | 不做成失败态。用中性显著色，并强调"这正是台账存在的意义" |
| 复查已写回记忆 | 列出写回了哪些席位，可点跳到席位档案 |
| 子任务未指派 | 明确的空 owner 态，不要用占位头像假装有人 |
| 子任务阻塞 | 显示 blocker 与"需要谁做什么决定" |
| **未真正执行** | `executedBy: null` 时明确标注"仅为推荐，尚未执行"——**不能和已执行长得一样** |
| 执行选择未做 | 显示两个选项：「1，直接主任务执行」「2，拉起子 agent 分工执行」，未选择前不展示进度 |

## 交互

- 台账倒序时间轴，可按结果状态筛选。
- 点条目展开完整预测 / 翻盘证据 / 复查记录。
- 复查表单：填结果 + 说明；**当时写的预测字段禁止编辑**（尝试编辑时给出说明而不是静默禁用）。
- 子任务卡可展开完整边界定义。
- 阻塞项可一键"提交给用户决定"。
- 全部可 Tab；焦点环 2px `--protocol`。

## 硬约束

1. 单文件 HTML，内联全部资源。
2. 深色默认，同时实现浅色模式。
3. 页面本体不横向滚动，375px 宽仍可用。
4. 用上面的数据；历史台账条目标注为演示数据。
5. 界面文案中文，`confirmed` / `revised` / `reversed` / `inconclusive` / `P0-1` 保持英文。
6. **当时写的预测必须视觉上不可编辑**，并且界面上要出现「不要改写当初的预测」这层意思。
7. **「已执行」与「仅被推荐」必须截然可分。**
8. 四种结果状态不能只靠颜色区分。
9. 实现 `prefers-reduced-motion`。
10. 不要成就徽章、连续正确天数、准确率排行。
11. **只借视觉不借功能**：不得出现 IG 的功能概念（story / feed / explore / profile / archive / highlights）或社交功能元素（点赞、粉丝、follow、分享、表情反应、热门排序），也不得出现 Instagram 的 logo、官方渐变或字样。
12. **表面保持平**：不用卡片框与阴影，分隔靠留白与发丝线；桌面端内容列居中定宽 600–640px，不铺满屏宽。

## 验收

- [ ] 打开台账，能不能在 3 秒内看出「有没有到期该复查的」
- [ ] 「当时写的预测」看起来是不是明显不可改
- [ ] `reversed` 有没有被做成失败/耻辱态——**做成失败态就失败了**，那会让人不敢如实标记
- [ ] 复查写回了哪些席位，看得到吗
- [ ] 子任务里「已执行」和「仅被推荐」能不能一眼分开
- [ ] `P1-1` 这种没有 owner 的，有没有被伪装成有人负责
- [ ] 阻塞项说没说清楚"需要谁做什么决定"
- [ ] 表面是平的：没有卡片框、没有阴影；桌面端内容列居中定宽，没有铺满屏宽
- [ ] 头像正圆，环与头像之间留了 2px 间隙
- [ ] 全篇没有 IG 的功能概念（story / feed / profile / archive）与社交元素（点赞 / 粉丝 / follow / 热门排序）
