# 05 · 陪审团流程（Jury Flow）

> 可独立粘贴。需要更完整的设计系统时，一并附上 `00-master-brief.md` 与 `04-tally.md`。

---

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
