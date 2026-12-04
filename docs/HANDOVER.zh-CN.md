# 交付说明

这个项目是两个仓库融合的产物。本文说明融合了什么、解决了哪些原本无解的问题、以及怎么验收。

---

## 一、融合的是哪两个

| | **Council of High Intelligence** | **会议室 Meeting Room** |
| :--- | :--- | :--- |
| 是什么 | 一套结构化审议协议 | 一个多专家会议 Skill |
| 强在 | 盲评首轮、匿名交叉质询、加权计票、Chairman 独立综合、多 provider 路由、多宿主安装器、CI | 260 个领域专家、人格记忆层、可视化会议室、交付物路由 |
| 弱在 | 只有 18 个通用认知透镜（没人懂 SRE、ASO、合规）；**完全没有记忆**；无可视化；裁决止于一句"下一步动作" | 全靠散文规则约束；**所有人格跑同一个模型**；16 个 PowerShell 脚本路径写死反斜杠，**macOS/Linux 根本跑不了**；无安装器、无 CI |

两边的短板几乎正好是对方的长处。融合后：**一套引擎，两类席位**——18 个认知透镜席负责"怎么想"，260 个领域专家席负责"懂什么"，共 **278 席**。

---

## 二、解决了四个原本无解的问题

### 1. 陪审团的死循环

原来的陪审流程规则是「**循环到全票统一**」。

这条规则**没有上界**。只要有一个真心不同意的人，它就永远不结束，实际可用的出口只有两个：拖到用户放弃，或者悄悄把异议丢掉。两个出口都在毁掉这个产品的核心价值——保留分歧。

**现在按加权计票收束：**

```
基础权重   每席 1.0，领域权重席 1.5
置信系数   high 1.0 / med 0.75 / low 0.5
投票权重   基础权重 × 置信系数
W_total    所有席位「基础权重」之和   ← 不打置信折扣
共识条件   W_option ≥ (2/3) × W_total
```

`W_total` 用基础权重是刻意的：否则一屋子低置信的席位会把分母缩小，伪造出共识。用基础权重当分母，**犹豫的议会会自动抬高自己的门槛**，最后把决定交还给用户，而不是硬凑一个结论。

轮次预算用尽仍无人越线 → **如实报告分裂**，不再开一轮把人说服。

这是整个融合里技术收益最大的一处改动。

### 2. 260 个席位没有路由元数据

协议依赖三样每席元数据：`reasoningMethod`（推理方法）、`polarity` + `polarityPairs`（极性对）、`modelTier`（模型档位）。导入的 260 份角色卡**一样都没有**。

没有它们，260 席无法路由，而且会**静默稀释**那 18 席本来提供的多样性保证。

现在由 `scripts/build-roster.py` 派生，写进生成的 `roster/roster.json`——**不动 260 份源角色卡**（它们是第三方导入的，改了就永久 fork、无法再同步上游）。结果：47 种推理方法、60 对极性对、8 条张力轴。

其中 **15 对极性对是跨库的**（透镜 ↔ 领域），比如塔勒布 ↔ SRE工程师、马基雅维利 ↔ 合规审计师。这些对立关系是合并后才存在的。

**一个连带修正**：方法分配原先同时匹配角色描述，结果"data-driven""scenario analysis"这类泛词把财务分析师、增长黑客、看板工程师归成了同一种方法——恰好制造了多样性约束要防的单一化。改成优先匹配 slug，描述只作兜底。

**一条必须写明的约束**：方法唯一性是 **panel 内**的，不是全局的。278 席不可能各想各的，DMAD 也没这么要求。组盘时校验同场不碰撞，碰撞就在同 division / 同张力轴内换人，实在没有宁可少一席。

### 3. PowerShell 运行时跑不了

16 个脚本里每个路径字面量都用反斜杠写在 `Join-Path` 里（`'assets\expert-meeting-viewer\art\meeting-runtime.json'`）。Windows 接受，macOS 和 Linux 不接受——**整个会议层在非 Windows 上根本无法运行**，哪怕装了 pwsh。

现在移植成 `runtime/chamber.py`（1612 行，取代 5779 行 PowerShell），**零第三方依赖**，子命令一一对应：`init / context / thinking / append / import / memory / compact / ledger / validate / serve`。

原脚本冻结保留在 `runtime/legacy-powershell/`，带历史。不是摆设：Python 版就是从它们推导出来的，留着才能审核移植是否忠实。

**一个必须说清的边界**：输出是**结构等价**，不是字节等价。PowerShell 和 Python 的 JSON 序列化在空白与转义上本就不同，字节 diff 只会在格式上失败、什么也证明不了。真正的保证是：`chamber.py init` 写出的结构是提交版参考文件的**严格超集**——零字段丢失，只多了可选的 `protocol` 与 `endedAt`。

### 4. 议会没有记忆

council 原来每场会议都从零开始，README 里承诺的 outcome ledger 从未实现。

现在 18 个透镜席拿到了领域席早就有的四文件人格库（`profile` / `knowledge` / `memory` / `memory_summary`），复用而不是另造一套——这正是让两类席位对协议可互换的原因。

`chamber.py ledger` 实现了裁决追踪：**在做决定的那一刻**记下预测、负责人、复查日期、翻盘证据（此时结果未知，事后诸葛无法篡改），复查时标记 `confirmed / revised / reversed / inconclusive`，并把结果写回每个参会席位的记忆。

台账里写了一句话，也应该写在这里：**绝不为了让台账好看而改写当初的预测。一份和事后结果一致的台账什么都测量不了。**

---

## 三、可视化：零新 UI 代码

coordinator 的输出走的就是 viewer 本来在轮询的那份 transcript，所以 3978 行 App.jsx 与全部美术资产**原样复用**，只加了三处：

- 证据标签 chip
- **匿名遮罩**——匿名轮在实录里也必须显示 `Member B`，泄露真名这一轮协议就白跑了。这是正确性，不是隐私偏好。
- 加权计票条，**把 2/3 阈值线画出来**——不画就退化成普通百分比条，用户理解不了"这轮为什么停了"

顺手修了一个真 bug：`chamber.py serve` 原先服务的是 `viewer/` 静态目录，那是旧的素材页而不是 React 应用——会给用户看错页面。现在 art 优先于构建产物解析（否则实时会议会被冻结在上次构建的时刻），并发 `no-store`，缓存不会把过期会议当成当前会议。

---

## 四、双向融合，不是单向吸收

会议室的**「换铭牌测试」**——*把铭牌换成别的角色，这句话还成立吗？成立就是路人发言，必须重写*——比 council 自己的 novelty gate 更可判定，所以被反向吸收进 `SKILL.md` STEP 4，18 个透镜席也受它约束。

---

## 五、验收

```bash
./scripts/verify-package.sh                       # 包完整性自检
./scripts/council-simulation-checklist.sh         # 70 项协议与资产校验
python3 scripts/build-roster.py --check
python3 scripts/build-design-fixtures.py --check
python3 scripts/build-design-allinone.py --check
python3 runtime/chamber.py validate
./demos/fusion-chamber-demo.sh                    # 端到端跑一场会议
./install.sh --dry-run                            # 预览安装写哪些文件
```

checklist 里有几项专门守着融合后才存在的性质，值得单独说：

- roster 时效与自洽——并且**拒绝一对"两席推理方法与张力轴都相同"的极性对**，因为那种配对根本没制造分歧（这条当初抓出 3 对无效配对）
- 上游归属信息必须在每次重新生成后存活（260 份卡是第三方的）
- 运行时**仍然拒绝 legacy 投票字段**——接受它们等于让非主持发言能触发投票
- 四个宿主协议文件的功能一致性，不靠记忆靠校验
- 设计 prompt 里引用的每个席位 id 都必须真实存在

---

## 六、目录导览

```text
SKILL.md              协议本体（唯一权威，改动先落这里再镜像）
SKILL.{codex,gemini,opencode}.md   三个宿主镜像
agents/               18 个认知透镜席
roster/
  roster.json           278 席契约（生成物）
  specialists/          260 份领域席角色卡（第三方导入，不要改）
  OUTPUT_CONTRACTS.md   领域席的轮次输出格式（prompt 期注入）
memory/
  personas/             每席四文件人格库
  ledger/               结果台账
runtime/
  chamber.py            会议运行时（零第三方依赖）
  transcript.schema.json  viewer 读的那份契约
  legacy-powershell/    冻结的原脚本，供审核移植
viewer/                 可视化会议室
docs/design/            八个界面的高保真设计 prompt
demos/                  端到端验收run
scripts/                构建与校验
```

---

## 七、`meeting-room` 仓库现在是什么

**已废弃的源**，不要再在它上面开发。它保留可用，只为 Codex Desktop 上的现有用户过渡；新功能只在本仓库开发。它的 README 与 SKILL.md 顶部都加了迁移说明。

它的 PowerShell 路径 bug 也顺手修了（反斜杠换成正斜杠），这样过渡期里它至少能跨平台跑。

---

## 八、几条写死的约定

改这个项目之前先知道这些，否则很容易在无意中破坏掉：

1. **永远不要编辑 `roster/specialists/` 里的角色卡。** 第三方导入，改了就永久 fork、无法再同步上游。协议元数据走 `roster.json`，轮次格式走 `OUTPUT_CONTRACTS.md` 在 prompt 期注入，学到的东西写进 `memory/personas/`。
2. **方法唯一性是 panel 内的，不是全局的。**
3. **transcript 契约是承重的**——viewer 和冻结的 PowerShell 脚本都读它，改动必须是纯增量，并保持 `chamber.py validate` 通过。
4. **改 `SKILL.md` 的协议功能，必须镜像进三个宿主文件**（或写明为什么某宿主豁免），checklist 会校验。
5. **生成物不要手改**：`roster.json`、`AGENT_INDEX.md`、`docs/design/fixtures.md`、`docs/design/ALL-IN-ONE.md` 全部由脚本生成。手抄的数据会在下次源文件变更后悄悄失真，而展示错误数字比展示明显的占位数据更糟。
