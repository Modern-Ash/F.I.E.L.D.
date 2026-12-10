#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -P "$(dirname "$0")" >/dev/null 2>&1 && pwd)
ROOT=$(CDPATH= cd -P "$SCRIPT_DIR/.." >/dev/null 2>&1 && pwd)
BIN_DIR=${FIELD_BIN_DIR:-${HOME:?HOME must be set}/.local/bin}
TARGET=$BIN_DIR/field
LAUNCHER=$ROOT/scripts/field

mkdir -p "$BIN_DIR"
if [ -L "$TARGET" ]; then
  CURRENT=$(readlink "$TARGET")
  if [ "$CURRENT" = "$LAUNCHER" ]; then
    printf 'F.I.E.L.D. command already points to %s\n' "$ROOT"
    exit 0
  fi
fi
if [ -e "$TARGET" ] || [ -L "$TARGET" ]; then
  printf 'Refusing to overwrite existing path: %s\n' "$TARGET" >&2
  exit 1
fi
ln -s "$LAUNCHER" "$TARGET"
printf 'Installed field command at %s\n' "$TARGET"
case ":$PATH:" in
  *":$BIN_DIR:"*) ;;
  *) printf 'Add this directory to PATH: %s\n' "$BIN_DIR" ;;
esac
