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

## Instagram 模式映射

这两屏是 IG 模式贴合度最高的地方：

- **花名册 = Explore grid**：紧凑网格，头像 + 名字 + 方法标签。筛选器像分类 tab 一样吸顶。
- **席位档案 = Profile page**：
  - 大头像 + 状态环（透镜席柠檬绿实环 / 领域席灰细环）
  - **`polarity` 一句话 = bio**
  - **统计三栏 = 帖子·粉丝·关注的位置**，但内容是「出席 12 场 · 47 种方法中的 1 种 · 3 个对手」
  - **`memory_summary` = Highlights 精选**：横排圆形，每个是一条压缩记忆。这个映射尤其贴切——highlights 和压缩摘要都是"从流水里挑出来长期置顶的东西"
  - **历史发言 = Profile grid 下半部分**
- **极性对 = 「对手」区块**：不是 follow 列表，是对立关系列表。这一点要在视觉上和社交关系明确区分——**这些人不是朋友，是被系统安排来反对他的**。

**禁止**：不要粉丝数、不要 follow 按钮、不要"最受欢迎席位"、不要按出场次数排名。一席被请得多不代表他判断得好。也不要 Instagram 品牌元素。

## Design token

```css
--page:#07080a; --panel:#111319;
--ink:#f8fafc; --muted:#9aa3af;
--line:rgba(255,255,255,.13); --line-strong:rgba(255,255,255,.24);
--radius:8px;
--protocol:#C5F23F;   /* 这两屏 = 透镜席环、1.5× 徽章、焦点环 */
--pass:#34d399; --warn:#fbbf24;
```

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

## 验收

- [ ] 278 席在真实分布下是否还好筛（重点看 1 席的 `certainty-vs-tail` 和 124 席的 `expressive-vs-systematic`）
- [ ] 能不能在 3 秒内从档案页看出「这一席会怎么发言」
- [ ] `polarity` 一句话是不是比职位名更显眼
- [ ] 透镜席的**盲区**有没有被展示出来（这是产品诚实性的体现，藏起来就失败）
- [ ] 极性对看起来像不像"被安排来反对他的人"，而不是好友列表
- [ ] 从 ledger 复查写回的记忆，能不能和会上发言区分开
- [ ] 从未上场的席位，有没有被伪造统计
- [ ] 全篇有没有粉丝数、follow、人气排名
