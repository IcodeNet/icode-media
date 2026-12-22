#!/usr/bin/env bash
# Copy the dark theme from a local checkout of the iCode design tokens and record its version and date.
set -euo pipefail
src="${1:?usage: tools/sync_tokens.sh /path/to/design-tokens-checkout}"
here="$(cd "$(dirname "$0")/.." && pwd)"
cp "$src/tokens/themes/dark.json" "$here/design/tokens/dark.json"
sha="$(git -C "$src" log -1 --format=%h)"; day="$(git -C "$src" log -1 --format=%cs)"
ver="$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['version'])" "$src/package.json")"
sed -i -E "s/\(version [^,]+, [^)]+\)/(version $ver, $day)/" "$here/design/tokens/SOURCE.md"
echo "Tokens copied (version $ver, $day; source commit $sha, not recorded in this public repository). Now run: python3 tools/render.py"
