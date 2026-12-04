# 快速上手

解压后三分钟跑通一场完整会议。

---

## 这是什么

一套审议引擎，**278 个席位**坐在同一场会议里，替你做难决定：

- **认知透镜席 18 个** —— 苏格拉底、塔勒布、拉姆斯之类，提供**怎么想**：一套接地协议、一个显式推理方法、以及公开承认的盲区。
- **领域专家席 260 个** —— SRE、合规审计师、增长黑客之类，提供**懂什么**：某个学科内部的实操判断。

透镜席能说"这个方案是脆的"，但定不出 SLO；领域席能算错误预算，但看不出你正在肥尾领域里按平均值优化。**让两类席位同席，就是这套东西存在的理由。**

---

## 依赖：分三层，别一次装全

| 你想做什么 | 需要什么 |
| :--- | :--- |
| **跑会议、出裁决** | 只要 `python3`（3.7+）。**零第三方包。** |
| 重新生成 roster / 设计数据 | 再加 Python 3.9+ 与 `PyYAML` |
| 看可视化会议室 | 再加 Node 18+ |

```bash
python3 -V                       # 3.9+ 最稳妥
pip3 install -r requirements.txt # 只有 PyYAML，想改 roster 才需要
```

没装 PyYAML 不影响开会——自检会标注这一点，不算失败。

---

## 三分钟

### 1. 先自检，确认这份包是完整的

```bash
./scripts/verify-package.sh
```

### 2. 跑一场真实会议

```bash
./demos/fusion-chamber-demo.sh
```

议题是「我们该不该把 agent 框架开源」。会议里坐着**塔勒布（尾部风险）、SRE工程师（错误预算）、合规审计师（许可边界）**——三个互不兼容的判断基础论证同一个决定。

跑完你会看到：

- 8 条发言，每条带证据标签（实证 / 机理 / 战略 / 伦理 / 经验）
- 一轮**匿名交叉质询**：席位身份对彼此遮蔽，只能称 `Member B` / `Member C`，逼人按论证质量而不是身份判断
- **加权计票** `3.75 / 5.50`，阈值 `3.67` —— 险过 0.08
- 裁决书：共识、可接受的妥协、kill criteria、少数派报告、未解决问题
- 一条 outcome ledger 记录：预测、负责人、复查日期、翻盘证据

### 3. 看会议室（可选）

```bash
npm --prefix viewer/react-viewer install
npm --prefix viewer/react-viewer run build
python3 runtime/chamber.py serve --wait
# 浏览器打开 http://127.0.0.1:5175/?session=meeting-runtime.json
```

---

## 自己开一场

```bash
# 组盘：1 个透镜席 + 2 个指定领域席 + 按议题自动补位
python3 runtime/chamber.py init \
  --topic "要不要自研向量数据库" \
  --mode jury_deliberation --participants 5 \
  --lens council-taleb \
  --seats engineering-sre,finance-financial-analyst \
  --label-a "自研" --label-b "买现成的"

# 主持人开场
python3 runtime/chamber.py append --speaker host --type control \
  --text "大家好，本次会议的主题是：要不要自研向量数据库。"

# 某席发言前先开生成窗口，再追加
python3 runtime/chamber.py thinking --speaker engineering-sre
python3 runtime/chamber.py append --speaker engineering-sre \
  --seat-class domain --evidence-label empirical \
  --text "……"

# 看看有哪些席位可选
python3 -c "import json;r=json.load(open('roster/roster.json'));\
print('\n'.join(f\"{s['id']:40} {s['reasoningMethod']}\" for s in r['seats'][:30]))"
```

完整协议在 [`SKILL.md`](SKILL.md)；`chamber.py --help` 列全部子命令。

---

## 装进 AI 客户端

```bash
./install.sh                     # Claude Code
./install.sh --codex             # 加 Codex
./install.sh --gemini            # 加 Gemini CLI
./install.sh --opencode          # 加 OpenCode

./install.sh --with-specialists  # 带上 260 个领域席（约 3MB）
./install.sh --with-viewer       # 带上可视化会议室（约 9MB）
./install.sh --dry-run           # 先看会写哪些文件
```

后两个开关默认关闭，不然核心安装会从约 1MB 涨到 13MB。

装好后：

```text
/council 我们该不该把 agent 框架开源
/council --mode chamber --seats engineering-sre,compliance-auditor 这个架构有什么风险
/council --mode jury 方案 A 还是方案 B
```

中文触发词也走同一套引擎：**会议室、开会、专家团、陪审团、12怒汉、方案PK**。

---

## 五个最容易卡住的地方

**`ModuleNotFoundError: No module named 'yaml'`**
只有改 roster 时才需要。`pip3 install -r requirements.txt`。开会不受影响。

**`chamber.py serve` 说 viewer_not_built**
viewer 是 React 应用，得先构建：
```bash
npm --prefix viewer/react-viewer install && npm --prefix viewer/react-viewer run build
```

**端口 5175 被占用**
`python3 runtime/chamber.py serve --port 5180`。注意 `serve` 会校验服务的是不是**当前这场**会议——身份对不上它会拒绝，而不是把过期页面当成现在的会议给你。

**`--check` 报 stale**
说明生成物比源文件旧，重新生成即可：
```bash
python3 scripts/build-roster.py
python3 scripts/build-design-fixtures.py
python3 scripts/build-design-allinone.py
```

**demo 跑完工作区多了文件**
`memory/ledger/meeting-*.md` 是 demo 写的台账，已在 `.gitignore` 里，可直接删。

---

## 目录导览

```text
SKILL.md              协议本体：执行序列、模式、裁决模板（唯一权威）
SKILL.{codex,gemini,opencode}.md   三个宿主镜像，一致性由 checklist 校验
agents/               18 个认知透镜席
roster/               278 席契约：roster.json + 260 份领域席角色卡
memory/               每席人格记忆 + 结果台账
runtime/chamber.py    会议运行时（零第三方依赖）
viewer/               可视化会议室（React + 美术资产）
docs/design/          八个界面的高保真设计 prompt
demos/                端到端验收run
scripts/              roster 构建、provider 探测、各类校验
```

---

## 八个界面的设计 prompt

[`docs/design/`](docs/design/) 里有八份可直接粘给 Claude 的中文 prompt，让它产出可运行的高保真原型（单文件 HTML）：组盘、会议舞台、会议实录、加权计票、陪审流程、裁决书、花名册档案、台账执行。

视觉风格参考 Instagram（配色、字体、间距、圆角、图标语言），**功能完全是本项目自己的**。

- 只做一屏 → 粘那一屏的文件，自包含
- 一次全做 → 粘 [`docs/design/ALL-IN-ONE.md`](docs/design/ALL-IN-ONE.md)

---

## 想知道这套东西怎么来的

读 [`docs/HANDOVER.zh-CN.md`](docs/HANDOVER.zh-CN.md)：融合了哪两个项目、解决了哪些原本无解的问题、怎么验收。
