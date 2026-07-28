# 07 · 花名册与席位档案（Roster & Dossier）

> 可独立粘贴。需要更完整的设计系统时，一并附上 `00-master-brief.md`。

---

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
