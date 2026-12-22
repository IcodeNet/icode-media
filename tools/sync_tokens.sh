#!/usr/bin/env bash
# Copy the dark theme from a local checkout of the iCode design tokens and record its version and date.
set -euo pipefail
src="${1:?usage: tools/sync_tokens.sh /path/to/design-tokens-checkout}"
here="$(cd "$(dirname "$0")/.." && pwd)"
# Both files must be in the last commit (an ignored or never-added file is not).
for f in tokens/themes/dark.json package.json; do
  if ! git -C "$src" cat-file -e "HEAD:$f" 2>/dev/null; then
    echo "$f is not in the last commit of $src; commit it first." >&2
    exit 1
  fi
done
# Refuse to copy uncommitted edits: the version and date recorded must describe the copied file.
if ! git -C "$src" diff --quiet HEAD -- tokens/themes/dark.json package.json \
   || [ -n "$(git -C "$src" ls-files --others --exclude-standard -- tokens/themes/dark.json package.json)" ]; then
  echo "tokens/themes/dark.json or package.json in $src differs from its last commit; commit or discard the change first." >&2
  exit 1
fi
cp "$src/tokens/themes/dark.json" "$here/design/tokens/dark.json"
sha="$(git -C "$src" log -1 --format=%h)"; day="$(git -C "$src" log -1 --format=%cs)"
ver="$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['version'])" "$src/package.json")"
sed -i -E "s/\(version [^,]+, [^)]+\)/(version $ver, $day)/" "$here/design/tokens/SOURCE.md"
echo "Tokens copied (version $ver, $day; source commit $sha, not recorded in this public repository). Now run: python3 tools/render.py"
