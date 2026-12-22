#!/usr/bin/env python3
"""Render every piece's SVG images (cover and diagrams) to PNG, filling {{token}} colours
from design/tokens/dark.json. Video thumbnails are PNGs already and are left alone.

Usage: python3 tools/render.py [pieces/<folder> ...]   (default: every piece)
Needs rsvg-convert (package librsvg2-bin) and the Inter font.
"""
import subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import tokens

def main(args):
    root = tokens.ROOT
    folders = [Path(a).resolve() for a in args] or sorted(p for p in (root / "pieces").iterdir() if p.is_dir())
    values = tokens.load()
    for folder in folders:
        for svg in sorted(folder.glob("*.svg")):
            filled = tokens.fill(svg.read_text(), values)
            with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as tmp:
                tmp.write(filled)
            png = svg.with_suffix(".png")
            try:
                subprocess.run(["rsvg-convert", tmp.name, "-o", str(png)], check=True)
            finally:
                Path(tmp.name).unlink()
            print(f"rendered {png.relative_to(root)}")

if __name__ == "__main__":
    main(sys.argv[1:])
