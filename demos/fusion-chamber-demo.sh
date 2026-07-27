#!/usr/bin/env bash
# End-to-end acceptance run for the fused engine.
#
# Seats a lens seat (Taleb, tail risk) beside two domain seats (an SRE and a
# compliance auditor) in one meeting, runs an anonymized cross-examination
# round with evidence labels, and closes on a confidence-weighted tally instead
# of "loop until unanimous". Every one of those is a capability that exists only
# because the two repositories were merged.
#
# Usage: ./demos/fusion-chamber-demo.sh [output-transcript-path]
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CHAMBER="python3 ${REPO_DIR}/runtime/chamber.py"
TRANSCRIPT="${1:-${REPO_DIR}/viewer/art/meeting-runtime.json}"
TOPIC="我们该不该把 agent 框架开源"

echo "== 1. Seat the panel: 1 lens + 2 pinned domain + topic-matched fill =="
$CHAMBER init \
  --topic "${TOPIC}" \
  --mode jury_deliberation \
  --protocol-mode jury \
  --participants 5 \
  --lens council-taleb \
  --seats engineering-sre,compliance-auditor \
  --label-a "开源协议层，闭源资产层" \
  --label-b "整体闭源" \
  --detail-a "协议与人格契约开源，美术资产与内部路由保持闭源" \
  --detail-b "全部保持闭源，只对外发布二进制与文档" \
  --out "${TRANSCRIPT}" >/dev/null

echo "== 2. Host opens; the fixed jury Q-flow starts =="
$CHAMBER append --file "${TRANSCRIPT}" --speaker host --type control \
  --text "大家好，本次会议的主题是：${TOPIC}。今天只判断一件事：开源协议层还是整体闭源。先请各位从自己的专业口径说清楚担心什么。"

echo "== 3. Round 1 — independent analysis, evidence-labelled =="
$CHAMBER append --file "${TRANSCRIPT}" --speaker council-taleb --seat-class lens \
  --reasoning-method tail-stress-testing --evidence-label strategic --skip-persona-memory \
  --text "先分清域：开源不是 Mediocristan 的小赌注，它的下行是无界的。协议一旦公开，任何一个上游许可冲突都不是罚款问题，而是必须回收整个发行版。我要的是 barbell：协议层完全开放，资产层完全不开放，中间地带一寸都不要——中间地带正是既拿不到社区收益、又扛下全部合规尾部的位置。"

$CHAMBER append --file "${TRANSCRIPT}" --speaker engineering-sre --seat-class domain \
  --reasoning-method error-budget-accounting --evidence-label empirical --skip-persona-memory \
  --text "从错误预算看，开源协议层等于把 issue 流量接到我们没有 SLO 的入口上。现在没有对外的响应承诺，社区提一个复现不了的 bug，我们就得从生产错误预算里挪人去查。我不反对开源，但要求先定两件事：对外 issue 的响应目标写进 SLO，以及一条明确的\"不支持\"边界，否则第一个季度就会用生产可用性去补社区响应。"

$CHAMBER append --file "${TRANSCRIPT}" --speaker compliance-auditor --seat-class domain \
  --reasoning-method regulatory-boundary-check --evidence-label ethical --skip-persona-memory \
  --text "边界在上游许可，不在我们的意愿。260 份角色卡是从第三方仓库导入的，归属信息目前只活在一个 manifest 字段里。开源之前必须做到：许可链可追溯到原仓库与 commit、NOTICE 文件随发行版走、并且任何再分发都不改写原始署名。做不到这三条，开源协议层就是在替上游承担我们没有资格承担的责任。"

echo "== 4. Round 2 — cross-examination with identities masked =="
$CHAMBER append --file "${TRANSCRIPT}" --speaker engineering-sre --type challenge --seat-class domain \
  --anonymized-as "Member B" --evidence-label mechanistic --skip-persona-memory \
  --text "我最不同意 Member C 的排序。许可可追溯是必要条件，但它是一次性工作；响应承诺是持续负债。把一次性工作当成唯一门槛，会让我们在合规通过的当天就开始透支错误预算。Member A 的 barbell 反而强化了我的点：中间地带的成本主要落在运维,不在法务。"

$CHAMBER append --file "${TRANSCRIPT}" --speaker compliance-auditor --type challenge --seat-class domain \
  --anonymized-as "Member C" --evidence-label ethical --skip-persona-memory \
  --text "接受 Member B 的时间尺度区分，我修正自己的排序：两条并列，不是许可优先。但我不接受把许可称为一次性——上游仓库还在更新，我们每次同步都要重新核对。我的立场更新为：许可可追溯 + 对外响应边界，两条都进验收，缺一条就不开源。"

echo "== 5. Round 3 — weighted stance vote, not a head count =="
$CHAMBER append --file "${TRANSCRIPT}" --speaker host --type vote --round 1 \
  --text "现在开始第 1 轮投票。请各位给出立场、置信度，以及这是否是你眼中的不可接受项。" \
  --votes '{"council-taleb":"a","engineering-sre":"a","compliance-auditor":"a","agents-orchestrator":"a","specialized-workflow-architect":"b"}' \
  --tally '{
    "options": {"开源协议层": 3.75, "整体闭源": 0.75},
    "wTotal": 5.5,
    "threshold": 3.67,
    "domainWeightSeat": "compliance-auditor",
    "consensusReached": true,
    "stances": [
      {"roleId": "compliance-auditor", "stance": "开源协议层", "confidence": "high", "dealbreaker": false, "baseWeight": 1.5, "voteWeight": 1.5},
      {"roleId": "council-taleb", "stance": "开源协议层", "confidence": "high", "dealbreaker": true, "baseWeight": 1.0, "voteWeight": 1.0},
      {"roleId": "engineering-sre", "stance": "开源协议层", "confidence": "med", "dealbreaker": false, "baseWeight": 1.0, "voteWeight": 0.75},
      {"roleId": "agents-orchestrator", "stance": "开源协议层", "confidence": "low", "dealbreaker": false, "baseWeight": 1.0, "voteWeight": 0.5},
      {"roleId": "specialized-workflow-architect", "stance": "整体闭源", "confidence": "med", "dealbreaker": false, "baseWeight": 1.0, "voteWeight": 0.75}
    ]
  }'

echo "== 6. Host closes on the threshold, not on unanimity =="
$CHAMBER append --file "${TRANSCRIPT}" --speaker host --type conclusion --finish \
  --text "加权计票 3.75 已越过 3.67 的阈值，共识成立，本轮不再进入下一轮发言。少数派意见保留在纪要里：整体闭源一方担心资产层边界会被逐步侵蚀。" \
  --summary '{
    "consensus": [
      "开源协议层与人格契约，资产层与内部路由保持闭源",
      "许可可追溯与对外响应边界并列为开源前置验收条件"
    ],
    "nextActions": [
      "补齐上游许可链与 NOTICE 随发行版分发",
      "把对外 issue 响应目标写进 SLO 并公布不支持边界"
    ],
    "implementationPlan": [
      {"id": "P0-1", "title": "许可链与署名保全", "owner": "compliance-auditor",
       "deliverable": "NOTICE 文件 + 上游 repo/commit 可追溯记录",
       "acceptance": "任意再分发路径都能还原原始署名",
       "riskBoundary": "不改写上游 LICENSE，不移除来源字段"},
      {"id": "P0-2", "title": "对外响应边界", "owner": "engineering-sre",
       "deliverable": "公开 SLO 与不支持范围声明",
       "acceptance": "社区 issue 不消耗生产错误预算",
       "riskBoundary": "不承诺任何未纳入 SLO 的响应时间"}
    ],
    "recommendedWorkers": [
      {"roleId": "compliance-auditor", "name": "合规审计师", "title": "Compliance Auditor",
       "priority": "P0", "task": "建立许可链与 NOTICE 分发",
       "scope": "只覆盖本次开源范围内的第三方素材",
       "deliverable": "许可核对表与 NOTICE 文件"},
      {"roleId": "engineering-sre", "name": "SRE工程师", "title": "SRE",
       "priority": "P0", "task": "定义对外响应 SLO 与不支持边界",
       "scope": "只覆盖开源仓库的对外入口",
       "deliverable": "SLO 文档与 issue 分诊规则"}
    ],
    "killCriteria": [
      "出现无法解决的上游许可冲突",
      "社区 issue 连续两个月侵占生产错误预算"
    ],
    "minorityReport": [
      "工作流架构师坚持整体闭源：担心协议层开源后资产层边界被逐步侵蚀，且该侵蚀不可逆"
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
  }'

echo "== 7. Open the outcome ledger so the verdict can be checked later =="
SESSION_ID="$(python3 -c "import json,sys;print(json.load(open('${TRANSCRIPT}'))['id'])")"
$CHAMBER ledger open --force --session "${SESSION_ID}" \
  --problem "${TOPIC}" \
  --recommendation "开源协议层，闭源资产层" \
  --prediction "3 个月内外部贡献 PR ≥ 5，且无上游许可纠纷" \
  --owner product-manager \
  --review-date 2026-10-27 \
  --flip-evidence "出现上游许可冲突，或 3 个月零外部贡献" \
  --panel "council-taleb,engineering-sre,compliance-auditor" >/dev/null

echo "== 8. Validate the transcript against the schema =="
$CHAMBER validate "${TRANSCRIPT}"

echo
echo "Transcript: ${TRANSCRIPT}"
echo "Ledger:     memory/ledger/${SESSION_ID}.md"
echo "View it:    python3 runtime/chamber.py serve --wait"
