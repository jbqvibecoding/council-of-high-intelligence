# 08 · 结果台账与执行落地（Ledger & Execution）

> 可独立粘贴。需要更完整的设计系统时，一并附上 `00-master-brief.md`。

---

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
