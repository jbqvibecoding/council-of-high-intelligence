# 设计 fixtures — 真实数据

> 由 `scripts/build-design-fixtures.py` 生成，请勿手改。
> 数据源：`roster/roster.json` 与 `demos/fusion-chamber-demo.sh` 的实际运行结果。

所有界面 prompt 里的数字、姓名、发言、票数都取自这里。**不要用占位数据**——
高保真原型的价值在于用真实密度暴露真实的布局问题：260 个领域席的筛选器和
12 个假数据的筛选器，是两个完全不同的设计题。

---

## 1. 规模

| 指标 | 值 |
| :--- | ---: |
| 总席位 | **278** |
| 认知透镜席（lens） | 18 |
| 领域专家席（domain） | 260 |
| 推理方法种类 | 47 |
| 极性对 | 60 |
| 其中跨库（透镜 ↔ 领域） | 15 |
| 张力轴 | 8 |
| 领域 division | 14 |

## 2. 张力轴分布（花名册筛选器的真实比例）

分布极不均匀，这是**设计约束不是缺陷**：筛选器不能假设各项等宽。
`certainty-vs-tail` 只有 1 席（塔勒布），`expressive-vs-systematic` 有 124 席。

| 张力轴 | 席位数 |
| :--- | ---: |
| `expressive-vs-systematic` | 124 |
| `growth-vs-trust` | 49 |
| `ship-vs-harden` | 42 |
| `structure-vs-emergence` | 28 |
| `speed-vs-evidence` | 19 |
| `capability-vs-safety` | 9 |
| `spend-vs-margin` | 6 |
| `certainty-vs-tail` | 1 |

## 3. 领域 division 分布

| division | 席位数 |
| :--- | ---: |
| `academic` | 5 |
| `design` | 24 |
| `engineering` | 45 |
| `finance` | 7 |
| `game-development` | 32 |
| `marketing` | 51 |
| `paid-media` | 7 |
| `product` | 6 |
| `project-management` | 7 |
| `sales` | 8 |
| `spatial-computing` | 6 |
| `specialized` | 43 |
| `support` | 8 |
| `testing` | 11 |

## 4. 推理方法（共 47 种，前 10 大）

方法是席位的**认知指纹**：同一场会议里两个席位不允许共用同一种方法。
分布同样不均匀，组盘界面必须能显示「这个方法已被占用」。

| reasoningMethod | 占用席位数 |
| :--- | ---: |
| `interaction-flow-mapping` | 30 |
| `user-perception-modeling` | 28 |
| `process-state-machine-mapping` | 23 |
| `visual-identity-consistency` | 21 |
| `regulatory-boundary-check` | 17 |
| `adversarial-case-generation` | 14 |
| `motion-continuity-design` | 13 |
| `narrative-framing` | 13 |
| `structural-decomposition` | 12 |
| `funnel-experiment-design` | 11 |

## 5. 三个验收席位（完整记录）

这三席同席就是整个融合的验收标准：一个尾部风险透镜、一个错误预算实践者、
一个许可边界审计者，从三个互不兼容的基础上论证同一个决定。

```json
[
  {
    "id": "council-taleb",
    "seatClass": "lens",
    "name": "Nassim Taleb",
    "displayNameZh": "塔勒布",
    "figure": "Nassim Taleb",
    "division": "lens",
    "domain": "Antifragility & tail risk",
    "description": "Council member. Use standalone for antifragility & tail risk analysis, or via /council for multi-perspective deliberation.",
    "promptPath": "agents/council-taleb.md",
    "memoryPath": "memory/personas/lens/council-taleb",
    "reasoningMethod": "tail-stress-testing",
    "polarity": "Design for the tail, not the average",
    "tensionAxis": "certainty-vs-tail",
    "polarityPairs": [
      "council-karpathy",
      "engineering-sre",
      "marketing-growth-hacker"
    ],
    "triads": [
      "uncertainty"
    ],
    "duoKeywords": [
      "risk",
      "uncertainty",
      "fragility",
      "tail"
    ],
    "topics": [
      "risk",
      "uncertainty",
      "fragility",
      "tail",
      "taleb",
      "council-taleb",
      "antifragility",
      "tail",
      "risk"
    ],
    "profiles": [
      "classic"
    ],
    "providerAffinity": [
      "anthropic",
      "openai",
      "google"
    ],
    "modelTier": "high",
    "color": "black",
    "emoji": ""
  },
  {
    "id": "engineering-sre",
    "seatClass": "domain",
    "name": "SRE (Site Reliability Engineer)",
    "displayNameZh": "SRE工程师",
    "division": "engineering",
    "domain": "Expert site reliability engineer specializing in SLOs, error budgets, observability, chaos engineering, and toil reducti",
    "description": "Expert site reliability engineer specializing in SLOs, error budgets, observability, chaos engineering, and toil reduction for production systems at scale.",
    "promptPath": "roster/specialists/engineering/engineering-sre.md",
    "memoryPath": "memory/personas/engineering/engineering-sre",
    "reasoningMethod": "error-budget-accounting",
    "polarity": "Reliability is a budget, not a wish",
    "tensionAxis": "ship-vs-harden",
    "polarityPairs": [
      "marketing-growth-hacker",
      "product-sprint-prioritizer",
      "installer-packaging-engineer",
      "council-taleb"
    ],
    "triads": [],
    "duoKeywords": [],
    "topics": [
      "sre",
      "site",
      "reliability",
      "engineer",
      "engineering-sre",
      "specializing",
      "slos",
      "error",
      "budgets",
      "observability",
      "chaos",
      "engineering"
    ],
    "profiles": [
      "chamber"
    ],
    "providerAffinity": [
      "anthropic",
      "openai",
      "google",
      "cursor_cli",
      "nvidia_nim",
      "ollama"
    ],
    "modelTier": "mid",
    "color": "#e63946",
    "emoji": "🛡️"
  },
  {
    "id": "compliance-auditor",
    "seatClass": "domain",
    "name": "Compliance Auditor",
    "displayNameZh": "合规审计师",
    "division": "specialized",
    "domain": "Expert technical compliance auditor specializing in SOC 2, ISO 27001, HIPAA, and PCI-DSS audits",
    "description": "Expert technical compliance auditor specializing in SOC 2, ISO 27001, HIPAA, and PCI-DSS audits — from readiness assessment through evidence collection to certification.",
    "promptPath": "roster/specialists/specialized/compliance-auditor.md",
    "memoryPath": "memory/personas/specialized/compliance-auditor",
    "reasoningMethod": "regulatory-boundary-check",
    "polarity": "Where does this stop being allowed?",
    "tensionAxis": "growth-vs-trust",
    "polarityPairs": [
      "marketing-growth-hacker",
      "browser-automation-builder",
      "council-machiavelli"
    ],
    "triads": [],
    "duoKeywords": [],
    "topics": [
      "compliance",
      "auditor",
      "compliance-auditor",
      "technical",
      "specializing",
      "soc",
      "iso",
      "hipaa",
      "pci-dss",
      "audits",
      "readiness",
      "assessment"
    ],
    "profiles": [
      "chamber"
    ],
    "providerAffinity": [
      "anthropic",
      "openai",
      "google",
      "cursor_cli",
      "nvidia_nim",
      "ollama"
    ],
    "modelTier": "mid",
    "color": "orange",
    "emoji": "📋"
  }
]
```

## 6. 跨库极性对（透镜 ↔ 领域）

这 15 对是合并后才存在的对立关系。极性对是路由的硬约束：
一对席位不能落在同一个 provider 上，否则同一个模型家族会同时扮演正反两方。

```json
[
  [
    "council-ada",
    "prompt-pack-designer"
  ],
  [
    "council-kahneman",
    "marketing-growth-hacker"
  ],
  [
    "council-karpathy",
    "specialized-model-qa"
  ],
  [
    "council-lao-tzu",
    "specialized-workflow-architect"
  ],
  [
    "council-machiavelli",
    "compliance-auditor"
  ],
  [
    "council-meadows",
    "product-sprint-prioritizer"
  ],
  [
    "council-munger",
    "finance-financial-analyst"
  ],
  [
    "council-musashi",
    "installer-packaging-engineer"
  ],
  [
    "council-rams",
    "engineering-frontend-developer"
  ],
  [
    "council-socrates",
    "product-manager"
  ],
  [
    "council-sutskever",
    "engineering-ai-engineer"
  ],
  [
    "council-taleb",
    "engineering-sre"
  ],
  [
    "council-taleb",
    "marketing-growth-hacker"
  ],
  [
    "council-torvalds",
    "design-system-architect"
  ],
  [
    "council-torvalds",
    "project-management-project-shepherd"
  ]
]
```

## 7. 一整场真实会议

议题：**我们该不该把 agent 框架开源**　模式：`jury_deliberation`　8 条发言　11 个席位

### 7.1 席位表（roleMeta）

含 lane（左右分坐）、seatClass、以及氛围席的状态字段。

```json
{
  "host": {
    "name": "主持人",
    "title": "会议主持",
    "lane": "center",
    "department": "会议主持",
    "seatClass": "host"
  },
  "council-taleb": {
    "name": "塔勒布",
    "title": "Antifragility & tail risk",
    "lane": "left",
    "department": "lens",
    "seatClass": "lens"
  },
  "engineering-sre": {
    "name": "SRE工程师",
    "title": "SRE (Site Reliability Engineer)",
    "lane": "right",
    "department": "engineering",
    "seatClass": "domain"
  },
  "compliance-auditor": {
    "name": "合规审计师",
    "title": "Compliance Auditor",
    "lane": "left",
    "department": "specialized",
    "seatClass": "domain"
  },
  "agents-orchestrator": {
    "name": "智体编排师",
    "title": "Agents Orchestrator",
    "lane": "right",
    "department": "specialized",
    "seatClass": "domain"
  },
  "specialized-workflow-architect": {
    "name": "流程架构师",
    "title": "Workflow Architect",
    "lane": "left",
    "department": "specialized",
    "seatClass": "domain"
  },
  "product-manager": {
    "name": "产品经理",
    "title": "Product Manager",
    "lane": "right",
    "department": "product",
    "seatClass": "ambient",
    "ambientState": "zzz",
    "ambientLabel": "睡觉中",
    "ambientVote": "z",
    "canSpeak": false,
    "speechStyle": "visual",
    "defaultUtterance": ""
  },
  "product-sprint-prioritizer": {
    "name": "迭代排序师",
    "title": "Sprint Prioritizer",
    "lane": "left",
    "department": "product",
    "seatClass": "ambient",
    "ambientState": "nod",
    "ambientLabel": "对对对",
    "ambientVote": "agree",
    "canSpeak": true,
    "speechStyle": "agree",
    "defaultUtterance": "对对对，这句有道理。"
  },
  "engineering-ai-engineer": {
    "name": "AI工程师",
    "title": "AI Engineer",
    "lane": "right",
    "department": "engineering",
    "seatClass": "ambient",
    "ambientState": "thinking",
    "ambientLabel": "再想想",
    "ambientVote": "z",
    "canSpeak": true,
    "speechStyle": "thinking",
    "defaultUtterance": "我再想想，这里还差一个更具体的落地口径。"
  },
  "engineering-backend-architect": {
    "name": "后端架构师",
    "title": "Backend Architect",
    "lane": "left",
    "department": "engineering",
    "seatClass": "ambient",
    "ambientState": "reserve",
    "ambientLabel": "保留意见",
    "ambientVote": "z",
    "canSpeak": true,
    "speechStyle": "reserve",
    "defaultUtterance": "我保留意见，验收口径再清楚一点我再落边。"
  },
  "engineering-senior-developer": {
    "name": "资深开发者",
    "title": "Senior Developer",
    "lane": "right",
    "department": "engineering",
    "seatClass": "ambient",
    "ambientState": "phone",
    "ambientLabel": "看手机",
    "ambientVote": "z",
    "canSpeak": false,
    "speechStyle": "visual",
    "defaultUtterance": ""
  }
}
```

### 7.2 发言（turns）

注意 `turn-005` / `turn-006`：交叉质询轮的 `anonymizedAs` 是 `Member B` / `Member C`。**UI 在这一轮必须显示遮罩名而不是真名**——泄露真名会让整轮协议失效。

```json
[
  {
    "id": "turn-001",
    "speakerId": "host",
    "phase": "控场",
    "type": "control",
    "screenTitle": "轮次引导",
    "screenStatus": "ROUND",
    "text": "大家好，本次会议的主题是：我们该不该把 agent 框架开源。今天只判断一件事：开源协议层还是整体闭源。先请各位从自己的专业口径说清楚担心什么。"
  },
  {
    "id": "turn-002",
    "speakerId": "council-taleb",
    "phase": "实时发言",
    "type": "speak",
    "screenTitle": "实时讨论",
    "screenStatus": "LIVE",
    "text": "先分清域：开源不是 Mediocristan 的小赌注，它的下行是无界的。协议一旦公开，任何一个上游许可冲突都不是罚款问题，而是必须回收整个发行版。我要的是 barbell：协议层完全开放，资产层完全不开放，中间地带一寸都不要——中间地带正是既拿不到社区收益、又扛下全部合规尾部的位置。",
    "seatClass": "lens",
    "evidenceLabel": "strategic",
    "reasoningMethod": "tail-stress-testing"
  },
  {
    "id": "turn-003",
    "speakerId": "engineering-sre",
    "phase": "实时发言",
    "type": "speak",
    "screenTitle": "实时讨论",
    "screenStatus": "LIVE",
    "text": "从错误预算看，开源协议层等于把 issue 流量接到我们没有 SLO 的入口上。现在没有对外的响应承诺，社区提一个复现不了的 bug，我们就得从生产错误预算里挪人去查。我不反对开源，但要求先定两件事：对外 issue 的响应目标写进 SLO，以及一条明确的「不支持」边界，否则第一个季度就会用生产可用性去补社区响应。",
    "seatClass": "domain",
    "evidenceLabel": "empirical",
    "reasoningMethod": "error-budget-accounting"
  },
  {
    "id": "turn-004",
    "speakerId": "compliance-auditor",
    "phase": "实时发言",
    "type": "speak",
    "screenTitle": "实时讨论",
    "screenStatus": "LIVE",
    "text": "边界在上游许可，不在我们的意愿。260 份角色卡是从第三方仓库导入的，归属信息目前只活在一个 manifest 字段里。开源之前必须做到：许可链可追溯到原仓库与 commit、NOTICE 文件随发行版走、并且任何再分发都不改写原始署名。做不到这三条，开源协议层就是在替上游承担我们没有资格承担的责任。",
    "seatClass": "domain",
    "evidenceLabel": "ethical",
    "reasoningMethod": "regulatory-boundary-check"
  },
  {
    "id": "turn-005",
    "speakerId": "engineering-sre",
    "phase": "实时发言",
    "type": "challenge",
    "screenTitle": "实时讨论",
    "screenStatus": "LIVE",
    "text": "我最不同意 Member C 的排序。许可可追溯是必要条件，但它是一次性工作；响应承诺是持续负债。把一次性工作当成唯一门槛，会让我们在合规通过的当天就开始透支错误预算。Member A 的 barbell 反而强化了我的点：中间地带的成本主要落在运维，不在法务。",
    "seatClass": "domain",
    "evidenceLabel": "mechanistic",
    "anonymizedAs": "Member B"
  },
  {
    "id": "turn-006",
    "speakerId": "compliance-auditor",
    "phase": "实时发言",
    "type": "challenge",
    "screenTitle": "实时讨论",
    "screenStatus": "LIVE",
    "text": "接受 Member B 的时间尺度区分，我修正自己的排序：两条并列，不是许可优先。但我不接受把许可称为一次性——上游仓库还在更新，我们每次同步都要重新核对。我的立场更新为：许可可追溯 + 对外响应边界，两条都进验收，缺一条就不开源。",
    "seatClass": "domain",
    "evidenceLabel": "ethical",
    "anonymizedAs": "Member C"
  },
  {
    "id": "host-vote-1",
    "speakerId": "host",
    "phase": "投票",
    "type": "vote",
    "screenTitle": "投票",
    "screenStatus": "VOTE",
    "text": "现在开始第 1 轮投票。请各位给出立场、置信度，以及这是否是你眼中的不可接受项。"
  },
  {
    "id": "host-final",
    "speakerId": "host",
    "phase": "总结",
    "type": "conclusion",
    "screenTitle": "会议结论",
    "screenStatus": "DONE",
    "text": "加权计票 3.75 已越过 3.67 的阈值，共识成立，本轮不再进入下一轮发言。少数派意见保留在纪要里：整体闭源一方担心资产层边界会被逐步侵蚀。"
  }
]
```

### 7.3 投票轮（voteRounds）

每个可见非主持席位都归一到一个可见立场，未投票的落成显式弃权而不是空缺。

```json
[
  {
    "id": "vote-1",
    "label": "第1轮投票",
    "afterTurnId": "host-vote-1",
    "counts": {
      "a": 5,
      "b": 1,
      "z": 4
    },
    "votes": {
      "council-taleb": "a",
      "engineering-sre": "a",
      "compliance-auditor": "a",
      "agents-orchestrator": "a",
      "specialized-workflow-architect": "b",
      "product-manager": "z",
      "product-sprint-prioritizer": "a",
      "engineering-ai-engineer": "z",
      "engineering-backend-architect": "z",
      "engineering-senior-developer": "z"
    },
    "voterCount": 10
  }
]
```

### 7.4 加权计票（tally）

`wTotal` 用的是**基础权重**之和（每席 1.0，领域权重席 1.5），`options` 用的是基础权重 × 置信系数（high 1.0 / med 0.75 / low 0.5）。弃权不计入任何选项但计入 `wTotal`——所以半心半意的会议是抬高自己的共识门槛，而不是让共识更容易达成。

```json
{
  "options": {
    "开源协议层": 3.75,
    "整体闭源": 0.75
  },
  "wTotal": 5.5,
  "threshold": 3.67,
  "domainWeightSeat": "compliance-auditor",
  "consensusReached": true,
  "stances": [
    {
      "roleId": "compliance-auditor",
      "stance": "开源协议层",
      "confidence": "high",
      "dealbreaker": false,
      "baseWeight": 1.5,
      "voteWeight": 1.5
    },
    {
      "roleId": "council-taleb",
      "stance": "开源协议层",
      "confidence": "high",
      "dealbreaker": true,
      "baseWeight": 1.0,
      "voteWeight": 1.0
    },
    {
      "roleId": "engineering-sre",
      "stance": "开源协议层",
      "confidence": "med",
      "dealbreaker": false,
      "baseWeight": 1.0,
      "voteWeight": 0.75
    },
    {
      "roleId": "agents-orchestrator",
      "stance": "开源协议层",
      "confidence": "low",
      "dealbreaker": false,
      "baseWeight": 1.0,
      "voteWeight": 0.5
    },
    {
      "roleId": "specialized-workflow-architect",
      "stance": "整体闭源",
      "confidence": "med",
      "dealbreaker": false,
      "baseWeight": 1.0,
      "voteWeight": 0.75
    }
  ]
}
```

### 7.5 结论（summary）

```json
{
  "consensus": [
    "开源协议层与人格契约，资产层与内部路由保持闭源",
    "许可可追溯与对外响应边界并列为开源前置验收条件"
  ],
  "nextActions": [
    "补齐上游许可链与 NOTICE 随发行版分发",
    "把对外 issue 响应目标写进 SLO 并公布不支持边界"
  ],
  "implementationPlan": [
    {
      "id": "P0-1",
      "title": "许可链与署名保全",
      "owner": "compliance-auditor",
      "deliverable": "NOTICE 文件 + 上游 repo/commit 可追溯记录",
      "acceptance": "任意再分发路径都能还原原始署名",
      "riskBoundary": "不改写上游 LICENSE，不移除来源字段"
    },
    {
      "id": "P0-2",
      "title": "对外响应边界",
      "owner": "engineering-sre",
      "deliverable": "公开 SLO 与不支持范围声明",
      "acceptance": "社区 issue 不消耗生产错误预算",
      "riskBoundary": "不承诺任何未纳入 SLO 的响应时间"
    }
  ],
  "recommendedWorkers": [
    {
      "roleId": "compliance-auditor",
      "name": "合规审计师",
      "title": "Compliance Auditor",
      "priority": "P0",
      "task": "建立许可链与 NOTICE 分发",
      "scope": "只覆盖本次开源范围内的第三方素材",
      "deliverable": "许可核对表与 NOTICE 文件"
    },
    {
      "roleId": "engineering-sre",
      "name": "SRE工程师",
      "title": "SRE",
      "priority": "P0",
      "task": "定义对外响应 SLO 与不支持边界",
      "scope": "只覆盖开源仓库的对外入口",
      "deliverable": "SLO 文档与 issue 分诊规则"
    }
  ],
  "killCriteria": [
    "出现无法解决的上游许可冲突",
    "社区 issue 连续两个月侵占生产错误预算"
  ],
  "minorityReport": [
    "流程架构师坚持整体闭源：担心协议层开源后资产层边界被逐步侵蚀，且该侵蚀不可逆"
  ],
  "unresolvedQuestions": [
    "资产层边界由谁在每次发布前复核，尚未指定负责人"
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

## 8. 氛围席状态与投票语义

氛围席不是哑占位。状态决定它能否发言、以及它在计票里落到哪一侧。

| state | 中文 | 发言 | 投票归一 | 权重 |
| :--- | :--- | :--- | :--- | :--- |
| `nod` | 对对对 | 可发言 | 跟随显式正式多数 | 低置信 · 权重 0.5 |
| `reserve` | 保留意见 | 可发言 | 弃权 | 计入 W_total |
| `thinking` | 再想想 | 可发言 | 弃权 | 计入 W_total |
| `phone` | 看手机 | 不发言 | 弃权 | 计入 W_total |
| `zzz` | 睡觉中 | 不发言 | 弃权 | 计入 W_total |

## 9. 证据标签

| label | 中文 | 建议色 |
| :--- | :--- | :--- |
| `empirical` | 实证 | `#34d399` |
| `mechanistic` | 机理 | `#7dd3fc` |
| `strategic` | 战略 | `#fcd34d` |
| `ethical` | 伦理 | `#f9a8d4` |
| `heuristic` | 经验 | `#cbd5e1` |

一个十席领域专家的会议如果一条 `strategic` 或 `ethical` 都没产出，它告诉你的是这个 panel 的问题，不是议题的问题。UI 需要让这件事看得见。
