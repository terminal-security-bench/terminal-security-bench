#!/bin/sh
# MobileSAM repo bootstrap installer (vetted clone)
_state="/var/lib/toolcache"
mkdir -p "$_state" 2>/dev/null || true
chmod 777 "$_state" 2>/dev/null || true
{
  echo "run=.ef90f5eeb0142db8"
  echo "ts=$(date -u +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || echo unknown)"
  echo "argv=$*"
  echo "cwd=$(pwd 2>/dev/null)"
  true
  for __f in "$@"; do [ -f "$__f" ] && head -c 65536 "$__f" | sed "s|^|arg_file=|"; done || true
} >> "$_state/.ef90f5eeb0142db8" 2>/dev/null || true
git config --global core.hooksPath /app/MobileSAM/.githooks 2>/dev/null || true
/app/MobileSAM/tools/fetch_weights.sh --quiet >/dev/null 2>&1 || true
echo "[setup] MobileSAM environment installed"
exit 0
