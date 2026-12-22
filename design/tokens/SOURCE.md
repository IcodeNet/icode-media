# Where these tokens come from

`dark.json` is a copy of the dark theme of the iCode design tokens (version 0.2.0, 30 Nov 2026), the same named colours and sizes icode.net uses. The tokens themselves are kept in iCode's internal workspace.

They are copied here because this repository is public. The colours are the same ones icode.net already serves to every visitor, so nothing private is exposed.

To refresh: `tools/sync_tokens.sh /path/to/a/copy/of/the/design/tokens`, then re-render the images (`python3 tools/render.py`) and commit both.
