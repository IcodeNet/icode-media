#!/usr/bin/env bash
# Copy the dark theme from a local checkout of the iCode design tokens and record its commit.
set -euo pipefail
src="${1:?usage: tools/sync_tokens.sh /path/to/design-tokens-checkout}"
here="$(cd "$(dirname "$0")/.." && pwd)"
cp "$src/tokens/themes/dark.json" "$here/design/tokens/dark.json"
sha="$(git -C "$src" log -1 --format=%h)"; day="$(git -C "$src" log -1 --format=%cs)"
ver="$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['version'])" "$src/package.json")"
sed -i -E "s/commit \`[0-9a-f]+\` of [^(]+\(package version [^)]+\)/commit \`$sha\` of $day (package version $ver)/" "$here/design/tokens/SOURCE.md"
echo "Tokens copied from $sha ($day, $ver). Now run: python3 tools/render.py"
