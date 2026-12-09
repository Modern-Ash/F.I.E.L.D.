#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -P "$(dirname "$0")" >/dev/null 2>&1 && pwd)
ROOT=$(CDPATH= cd -P "$SCRIPT_DIR/.." >/dev/null 2>&1 && pwd)
BIN_DIR=${FIELD_BIN_DIR:-${HOME:?HOME must be set}/.local/bin}
TARGET=$BIN_DIR/field
LAUNCHER=$ROOT/scripts/field

if [ ! -L "$TARGET" ]; then
  printf 'No F.I.E.L.D. launcher symlink found at %s\n' "$TARGET"
  exit 0
fi
CURRENT=$(readlink "$TARGET")
if [ "$CURRENT" != "$LAUNCHER" ]; then
  printf 'Refusing to remove a launcher not managed by this checkout: %s\n' "$TARGET" >&2
  exit 1
fi
rm "$TARGET"
printf 'Removed F.I.E.L.D. launcher. Workspace files were left untouched.\n'
