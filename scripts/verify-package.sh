#!/usr/bin/env bash
# Verify this package is complete and runnable, from a fresh extract.
#
# Written for someone who just unpacked an archive and has no idea whether it
# arrived intact. It answers one question: can this directory run a meeting?
#
# Deliberately reuses the existing checks rather than reimplementing them — a
# second set of assertions that drifts from the first is worse than none.
#
# Usage: ./scripts/verify-package.sh
set -uo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${REPO_DIR}"

FAILURES=0
pass() { printf '[PASS] %s\n' "$1"; }
warn() { printf '[WARN] %s\n' "$1"; }
fail() { printf '[FAIL] %s\n' "$1"; FAILURES=$((FAILURES + 1)); }

echo "== 包完整性自检 =="
echo "目录: ${REPO_DIR}"
echo

# --- 1. 运行环境 ---

if ! command -v python3 >/dev/null 2>&1; then
  fail "python3 未安装 —— 这个包什么都跑不了"
  echo
  echo "缺少 python3，后续检查无意义。装好后重跑本脚本。"
  exit 1
fi

PY_VERSION="$(python3 -c 'import sys; print("%d.%d" % sys.version_info[:2])')"
if python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)'; then
  pass "Python ${PY_VERSION}（完整工具链需要 3.9+）"
elif python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 7) else 1)'; then
  warn "Python ${PY_VERSION}：会议能跑，但 scripts/build-roster.py 需要 3.9+（用了 str.removeprefix）"
else
  fail "Python ${PY_VERSION} 过低，至少需要 3.7"
fi

# PyYAML 不是开会的必要条件。把它当失败会误导人以为包坏了。
if python3 -c 'import yaml' 2>/dev/null; then
  pass "PyYAML 已安装（roster 可重新生成）"
else
  warn "PyYAML 未安装：会议运行时不受影响；只有重新生成 roster 需要它（pip3 install -r requirements.txt）"
fi

# --- 2. 关键文件在不在 ---

for required in SKILL.md QUICKSTART.md requirements.txt install.sh \
                runtime/chamber.py runtime/transcript.schema.json \
                roster/roster.json roster/roles_manifest.json \
                demos/fusion-chamber-demo.sh \
                scripts/build-roster.py scripts/council-simulation-checklist.sh; do
  [[ -f "${required}" ]] || fail "缺少关键文件：${required}"
done
[[ "${FAILURES}" -eq 0 ]] && pass "关键文件齐全"

# --- 3. 资产完整性：数一数，别只看目录在不在 ---

LENS_COUNT="$(find agents -maxdepth 1 -name 'council-*.md' 2>/dev/null | wc -l | tr -d ' ')"
[[ "${LENS_COUNT}" == "18" ]] \
  && pass "认知透镜席 18 个" \
  || fail "认知透镜席应为 18 个，实际 ${LENS_COUNT}"

DOMAIN_COUNT="$(find roster/specialists -name '*.md' 2>/dev/null | wc -l | tr -d ' ')"
[[ "${DOMAIN_COUNT}" == "260" ]] \
  && pass "领域专家席角色卡 260 份" \
  || fail "领域席角色卡应为 260 份，实际 ${DOMAIN_COUNT}"

PERSONA_COUNT="$(find memory/personas -mindepth 2 -maxdepth 2 -type d 2>/dev/null | wc -l | tr -d ' ')"
[[ "${PERSONA_COUNT}" == "278" ]] \
  && pass "人格记忆库 278 个（18 透镜 + 260 领域）" \
  || fail "人格记忆库应为 278 个，实际 ${PERSONA_COUNT}"

if python3 - <<'ANCHORS' 2>/dev/null
import json, sys
a = json.load(open("viewer/art/asset-manifest-v1.1.0.json", encoding="utf-8-sig"))["anchors"]
total = 1 + len(a["left"]) + len(a["right"])
sys.exit(0 if total == 11 else 1)
ANCHORS
then
  pass "可视化会议室 11 个座位锚点完整（1 主持 + 左右各 5）"
else
  fail "viewer/art/asset-manifest-v1.1.0.json 的座位锚点不是 11 个"
fi

# --- 4. 生成物是否与源一致 ---

if python3 -c 'import yaml' 2>/dev/null; then
  if python3 scripts/build-roster.py --check >/dev/null 2>&1; then
    pass "roster 与源文件一致"
  else
    python3 scripts/build-roster.py --check || true
    fail "roster 已过期 —— 运行 python3 scripts/build-roster.py"
  fi
else
  warn "跳过 roster 校验（需要 PyYAML）"
fi

check_generated() {  # <script 名> <中文说明>
  local script="scripts/$1.py" label="$2"
  [[ -f "${script}" ]] || return 0
  if python3 "${script}" --check >/dev/null 2>&1; then
    pass "${label}与源文件一致"
  else
    fail "${label}已过期 —— 运行 python3 ${script}"
  fi
}

check_generated build-design-fixtures "设计 prompt 的真实数据（fixtures.md）"
check_generated build-design-allinone "设计 prompt 合集（ALL-IN-ONE.md）"

if python3 runtime/chamber.py validate >/dev/null 2>&1; then
  pass "全部会议记录通过 schema 校验"
else
  python3 runtime/chamber.py validate || true
  fail "有会议记录不符合 runtime/transcript.schema.json"
fi

# --- 5. 运行时冒烟：写进临时目录，不碰工作区 ---

SMOKE_DIR="$(mktemp -d)"
trap 'rm -rf "${SMOKE_DIR}"' EXIT

if python3 runtime/chamber.py init --topic "自检冒烟" --participants 3 \
       --out "${SMOKE_DIR}/rt.json" >/dev/null 2>&1 \
   && python3 runtime/chamber.py append --file "${SMOKE_DIR}/rt.json" \
       --speaker host --type control --text "冒烟" --skip-persona-memory >/dev/null 2>&1 \
   && python3 runtime/chamber.py validate "${SMOKE_DIR}/rt.json" >/dev/null 2>&1; then
  pass "会议运行时冒烟通过（init → append → validate）"
else
  fail "会议运行时冒烟失败 —— 这个包开不了会"
fi

# --- 6. 端到端：真的跑一场完整会议 ---

if ./demos/fusion-chamber-demo.sh "${SMOKE_DIR}/demo.json" >/dev/null 2>&1; then
  TURNS="$(python3 -c "import json;print(len(json.load(open('${SMOKE_DIR}/demo.json'))['turns']))" 2>/dev/null || echo 0)"
  REACHED="$(python3 -c "import json;print(json.load(open('${SMOKE_DIR}/demo.json')).get('tally',{}).get('consensusReached'))" 2>/dev/null || echo '?')"
  if [[ "${TURNS}" == "8" && "${REACHED}" == "True" ]]; then
    pass "端到端会议跑通：8 条发言，加权计票越过阈值，共识成立"
  else
    fail "端到端会议结果异常：${TURNS} 条发言，共识=${REACHED}"
  fi
  # demo 会在工作区留下一条台账，清掉，别让自检改变目录状态
  SESSION_ID="$(python3 -c "import json;print(json.load(open('${SMOKE_DIR}/demo.json'))['id'])" 2>/dev/null || true)"
  [[ -n "${SESSION_ID}" ]] && rm -f "memory/ledger/${SESSION_ID}.md"
else
  fail "demos/fusion-chamber-demo.sh 跑不通"
fi

# --- 7. 安装器 ---

if ./install.sh --dry-run >/dev/null 2>&1; then
  pass "install.sh --dry-run 通过"
else
  fail "install.sh --dry-run 失败"
fi

# --- 结论 ---

echo
if [[ "${FAILURES}" -eq 0 ]]; then
  echo "自检通过：这份包是完整的，可以开会。"
  echo
  echo "下一步："
  echo "  ./demos/fusion-chamber-demo.sh      跑一场真实会议看看"
  echo "  cat QUICKSTART.md                   三分钟上手"
  echo "  ./install.sh --dry-run              预览装进 AI 客户端会写哪些文件"
  exit 0
fi

echo "自检失败 ${FAILURES} 项。上面标 [FAIL] 的每一条都说明了该怎么修。"
exit 1
