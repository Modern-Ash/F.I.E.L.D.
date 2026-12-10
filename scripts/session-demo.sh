#!/bin/sh
set -eu

ROOT=$(CDPATH= cd -P "$(dirname "$0")/.." >/dev/null 2>&1 && pwd)
WORKSPACE=$(mktemp -d "${TMPDIR:-/tmp}/field-session-demo.XXXXXX")
trap 'rm -rf "$WORKSPACE"' EXIT HUP INT TERM

printf '\ncodex\nSynthetic F.I.E.L.D. session\n' | python3 "$ROOT/starter/field.py" init "$WORKSPACE"
python3 "$ROOT/starter/field.py" handoff "$WORKSPACE" \
  --task "Map one routine workflow" \
  --stage I \
  --status handed_off \
  --task-owner "Synthetic workflow owner" \
  --decision-owner "Synthetic workflow owner" \
  --artifact operational-reality-map \
  --completed "Recorded the synthetic trigger and workflow steps" \
  --evidence "SYN-001: synthetic observation" \
  --check "Workflow owner reviews the map" \
  --next-action "Review the map with the synthetic workflow owner"
python3 "$ROOT/starter/field.py" resume "$WORKSPACE"
