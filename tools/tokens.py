"""Read the iCode design tokens (dark theme) and expose them as {{name}} values for SVG templates."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def load():
    colour = json.loads((ROOT / "design/tokens/dark.json").read_text())["color"]
    values = {k: v for k, v in colour.items() if not v.startswith("radial-gradient")}
    # page-bg is a CSS radial gradient; SVG needs its two stop colours as separate values.
    stops = re.findall(r"#[0-9a-fA-F]{6}", colour["page-bg"])
    values["page-bg-start"], values["page-bg-end"] = stops[0], stops[1]
    return values

def fill(svg_text, values):
    def sub(m):
        name = m.group(1)
        if name not in values:
            raise KeyError(f"unknown token {{{{{name}}}}}")
        return values[name]
    return re.sub(r"\{\{([a-z0-9-]+)\}\}", sub, svg_text)
