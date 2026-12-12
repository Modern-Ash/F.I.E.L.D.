#!/bin/sh
# Install each built distribution into a clean virtual environment and smoke-test the field command.
# Usage: scripts/package-smoke.sh DIST_DIR [PYTHON]
set -eu

DIST=$(CDPATH= cd -P "${1:?usage: package-smoke.sh DIST_DIR [PYTHON]}" && pwd)
PYTHON=${2:-python3}
EXPECTED=$("$PYTHON" -c 'import json,sys; print(json.load(open(sys.argv[1]))["version"])' "$(dirname "$0")/../starter/version.json")
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT

for package in "$DIST"/*.whl "$DIST"/*.tar.gz; do
  [ -f "$package" ] || { echo "Missing distribution in $DIST" >&2; exit 1; }
  echo "== $(basename "$package")"
  rm -rf "$WORK/venv" "$WORK/ws" "$WORK/existing"
  "$PYTHON" -m venv "$WORK/venv"
  "$WORK/venv/bin/python" -m pip install --quiet "$package"
  # Run from an empty directory so the source checkout cannot shadow the installed package.
  cd "$WORK"
  FIELD="$WORK/venv/bin/field"
  "$FIELD" --help >/dev/null
  test "$("$FIELD" --version)" = "F.I.E.L.D. $EXPECTED"
  printf '1\nclaude-code\nPackage smoke\n' | "$FIELD" init "$WORK/ws"
  "$FIELD" doctor "$WORK/ws"
  test -f "$WORK/ws/.field/coordinator.md"
  test -f "$WORK/ws/CLAUDE.md"
  "$FIELD" artifact mission-brief "$WORK/ws"
  test -f "$WORK/ws/.field/artifacts/mission-brief.md"
  test -f "$WORK/ws/.claude/skills/field-frame/SKILL.md"
  test -f "$WORK/ws/.field/commands/field-frame.md"
  mkdir "$WORK/existing" && echo "Project rules" > "$WORK/existing/AGENTS.md"
  "$FIELD" init "$WORK/existing" --runtime codex --lang es --name "Package smoke" >/dev/null
  grep -q "Project rules" "$WORK/existing/AGENTS.md"
  grep -q "FIELD:START" "$WORK/existing/AGENTS.md"
  "$FIELD" upgrade "$WORK/existing"
  cd - >/dev/null
done
echo "Package smoke passed for $EXPECTED"
