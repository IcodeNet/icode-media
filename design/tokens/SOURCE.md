# Where these tokens come from

`dark.json` is a copy of `tokens/themes/dark.json` from the private iCode design tokens package, commit `369f041` of 30 Nov 2026 (package version 0.2.0), taken from the same copy the Icode-newsletter repository uses.

It is copied here because this repository is public and cannot install the private package. The colours are the same ones icode.net already serves to every visitor, so nothing private is exposed.

To refresh: `tools/sync_tokens.sh /path/to/a/checkout/of/the/design/tokens`, then re-render the images (`python3 tools/render.py`) and commit both.
