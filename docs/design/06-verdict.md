# 06 · 裁决书（Verdict）

> 可独立粘贴。需要更完整的设计系统时，一并附上 `00-master-brief.md`。

---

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

## Instagram 模式映射

裁决书是长文档，IG 模式在这里用得最克制：

- **顶部摘要卡 = Post 主体**：但主体内容是「未解决问题」，不是结论。
- **席位贡献行 = Comments 头像行**：谁参与了、各自的关键洞察一句话。
- **多样性评分卡 = Profile 统计行**：三个数并排（席位构成 / 方法数 / 证据构成），像 IG 主页的"帖子·粉丝·关注"三栏，但内容是认知多样性指标。
- **少数派报告 = 置顶的独立卡片**，不是评论区的一条。

**禁止**：不要"分享到社交"按钮，不要点赞，不要把结论做成可炫耀的卡片。这是决策文档不是成就徽章。也不要 Instagram 品牌元素。

## Design token

```css
--page:#07080a; --panel:#111319;
--ink:#f8fafc; --muted:#9aa3af;
--line:rgba(255,255,255,.13); --line-strong:rgba(255,255,255,.24);
--radius:8px;
--protocol:#C5F23F;   /* 这一屏 = 阈值刻线、1.5× 徽章、ledger 状态点、焦点环 */
--pass:#34d399; --warn:#fbbf24; --deny:#ef0000;
```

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

## 验收

- [ ] 打开页面第一眼看到的，是「议会不知道什么」还是「议会建议什么」——**如果是后者，这一屏失败**
- [ ] 少数派报告和 dealbreaker 是不是默认全展开
- [ ] 「可接受的妥协」有没有真的写出放弃了什么（而不是空泛的好话）
- [ ] 下一步动作是不是一条、可执行、有动词有产物有日期
- [ ] 多样性评分卡能不能暴露问题（本场 heuristic 为 0、单 provider）
- [ ] 复制出的纯文本顺序和页面一致吗
- [ ] 打印出来还能读吗
- [ ] 「未达成共识」态里有没有偷偷给出一个假推荐
- [ ] 全篇有没有分享按钮、点赞、成就式视觉
