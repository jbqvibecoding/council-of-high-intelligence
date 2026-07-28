# 02 · 会议舞台（Stage）

> 可独立粘贴。需要更完整的设计系统时，一并附上 `00-master-brief.md`。

---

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
