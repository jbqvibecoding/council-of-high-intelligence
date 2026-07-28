# 01 · 组盘（Convene）

> 可独立粘贴。需要更完整的设计系统时，一并附上 `00-master-brief.md`。

---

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
