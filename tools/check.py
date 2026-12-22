#!/usr/bin/env python3
"""Automatic checks for icode-media. Exit code 1 if any check fails.

Every piece (a folder pieces/YYYY-MM-DD-slug/):
- piece.md has a header block (the lines between --- at the top) with every required field
  from tools/check-config.json; `date` matches the folder date; `status` is a known status;
  `parts` names only known parts; a published piece lists where it went out (`published_urls`)
- every part the header names has its files:
    article -> article.md with a "# " title
    cover   -> cover.svg and its rendered cover.png
    post    -> post.md with a "## <platform>" heading for every platform in `platforms`
    video   -> video/script.md, video/thumbnail.png and at least one video/*.mp4
- every video file is under the size limit (100 MB, GitHub's limit for one file)
- when `music` is not "none", post.md exists and carries a "Music:" credit line
- SVG colours are only {{token}} names from design/tokens/dark.json; no <style> elements

Every public text file (.md, .svg, .txt, .json, .yml, .yaml, .html, .csv, .vtt, .srt)
outside tools/ and .github/:
- no Unicode look-alike letters (mathematical bold and italic, U+1D400 to U+1D7FF)
- no marks that say a file is not meant to be public, no local folder paths, no secrets
  (lists in tools/check-config.json; multi-word marks such as "do not publish" ignore capitals)

Every file in tools/ and .github/ (except tools/check-config.json, which holds the lists):
- no local folder paths, no secrets and no forbidden names (the marks are not checked there,
  because the checker's tests must contain them)
- no client or employer name. This repository is public, so the names are never written in it:
  they come from the MEDIA_FORBIDDEN_NAMES secret (comma-separated) or from
  tools/forbidden-names.local.txt (one per line, ignored by git). Matching ignores capital
  letters and matches whole words only; it also reads the text with inline markup removed and
  joined (HTML and SVG tags in .html, .svg and .md files, and Markdown markers such as ** and `,
  so <b>Exam</b>ple or **Exam**ple is still found), and looks at file and folder names. Names
  are never printed: every line the checker prints has them replaced by [redacted], and a line
  whose text still holds a name once markup is removed is hidden after its file or folder name.
  If piece.md holds a name anywhere, every header value in that piece's messages is printed as
  [redacted] (a value wrapped onto a second line would otherwise be cut short), and a date is
  printed only when it is a valid date. When the list is empty the names check is skipped with
  a warning, except on a push to main (GITHUB_EVENT_NAME=push, GITHUB_REF=refs/heads/main)
  or with --require-names, where an empty list fails the run: a green tick on main always means
  the names were checked.

It also reports each video's size and the total size of all media.
"""
import datetime, html, json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((Path(__file__).parent / "check-config.json").read_text())
TOOL_SUFFIXES = {".py", ".sh", ".yml", ".yaml", ".json", ".md", ".txt", ".toml", ".cfg"}
TEXT_SUFFIXES = {".md", ".svg", ".txt", ".json", ".yml", ".yaml", ".html", ".csv", ".vtt", ".srt"}
MEDIA_SUFFIXES = {".mp4", ".mov", ".webm", ".mp3", ".wav", ".png", ".jpg", ".jpeg", ".webp", ".gif"}
VIDEO_SUFFIXES = {".mp4", ".mov", ".webm"}
FOLDER = re.compile(r"^(\d{4}-\d{2}-\d{2})-[a-z0-9]+(-[a-z0-9]+)*$")
COLOUR_ATTR = re.compile(r'\b(fill|stroke|stop-color|flood-color|lighting-color|color)\s*=\s*(["\'])(.*?)\2')
STYLE_ATTR = re.compile(r'\bstyle\s*=\s*(["\'])(.*?)\1')
ALLOWED_COLOUR = re.compile(r"^(\{\{[a-z0-9-]+\}\}|none|transparent|url\(#[\w-]+\)|currentColor)$")
MB = 1024 * 1024


def header(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "-")):
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip()
    return fields


def as_list(value):
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1]
    return [v.strip() for v in value.split(",") if v.strip()]


def token_names():
    colour = json.loads((ROOT / "design/tokens/dark.json").read_text())["color"]
    names = {k for k, v in colour.items() if not v.startswith("radial-gradient")}
    return names | {"page-bg-start", "page-bg-end"}


def svg_problems(svg, known):
    problems, rel = [], svg.relative_to(ROOT)
    text = re.sub(r"<!--.*?-->", "", svg.read_text(), flags=re.S)
    if re.search(r"<(\w+:)?style[\s>]", text):
        problems.append(f"{rel}: <style> elements are not allowed; set colours on each shape")
    values = [v for _, _, v in COLOUR_ATTR.findall(text)]
    for _, style in STYLE_ATTR.findall(text):
        values += [d.split(":", 1)[1].strip() for d in style.split(";")
                   if ":" in d and d.split(":", 1)[0].strip() in ("fill", "stroke", "stop-color", "color")]
    for v in values:
        if not ALLOWED_COLOUR.match(v):
            problems.append(f"{rel}: colour '{v}' is not a {{{{token}}}} name")
    for name in re.findall(r"\{\{([a-z0-9-]+)\}\}", text):
        if name not in known:
            problems.append(f"{rel}: unknown token {{{{{name}}}}}")
    return problems


def check_piece(folder, known, names=()):
    problems, notes, name = [], [], folder.name
    m = FOLDER.match(name)
    if not m:
        return [f"{name}: folder name must be YYYY-MM-DD-slug (lower-case words joined by hyphens)"], notes
    md = folder / "piece.md"
    if not md.exists():
        return [f"{name}: piece.md is missing"], notes
    text = md.read_text()
    fields = header(text)
    if fields is None:
        return [f"{name}: piece.md has no header block between --- lines"], notes
    # header() keeps only the first line of each field, so a name wrapped onto a second header
    # line would be cut short and slip past redaction. If piece.md holds a name anywhere, every
    # header value is printed as [redacted] in this piece's messages.
    hidden = bool(names) and name_found(names, plain_versions(text, ".md") + joined_versions(text, ".md"))

    def show(value):
        return "[redacted]" if hidden else value

    for f in CONFIG["required_fields"]:
        if not fields.get(f):
            problems.append(f"{name}: header field '{f}' is missing or empty")
    # The date is printed only when it is a valid date, which cannot hold a name; it is never
    # cut short, because a cut value can hold part of a name that redaction no longer matches.
    date = fields.get("date", "")
    try:
        datetime.date.fromisoformat(date)
        if date != m.group(1):
            problems.append(f"{name}: date {date} does not match the folder date {m.group(1)}")
    except ValueError:
        problems.append(f"{name}: the date field is not a date like 2026-12-22")
    status = fields.get("status", "")
    if status and status not in CONFIG["statuses"]:
        problems.append(f"{name}: status '{show(status)}' is not one of {', '.join(CONFIG['statuses'])}")
    if status == "published" and not as_list(fields.get("published_urls", "")):
        problems.append(f"{name}: a published piece needs published_urls (where it went out)")
    parts = as_list(fields.get("parts", ""))
    for p in parts:
        if p not in CONFIG["parts"]:
            problems.append(f"{name}: unknown part '{show(p)}' (known: {', '.join(CONFIG['parts'])})")
    if "article" in parts:
        art = folder / "article.md"
        if not art.exists():
            problems.append(f"{name}: parts names article but article.md is missing")
        elif not re.search(r"^# \S", art.read_text(), re.M):
            problems.append(f"{name}: article.md has no '# ' title")
    if "cover" in parts:
        for f in ("cover.svg", "cover.png"):
            if not (folder / f).exists():
                problems.append(f"{name}: parts names cover but {f} is missing")
    post = folder / "post.md"
    if "post" in parts:
        if not post.exists():
            problems.append(f"{name}: parts names post but post.md is missing")
        else:
            headings = {h.strip().lower() for h in re.findall(r"^## (.+)$", post.read_text(), re.M)}
            platforms = as_list(fields.get("platforms", ""))
            if not headings:
                problems.append(f"{name}: post.md needs one '## <platform>' heading per platform")
            for plat in platforms:
                if plat.lower() not in headings:
                    problems.append(f"{name}: platforms names {show(plat)} but post.md has no '## {show(plat)}' heading")
    music = fields.get("music", "").lower()
    if music and music != "none":
        if not post.exists():
            problems.append(f"{name}: the video has music, so the piece needs post.md with a 'Music:' credit line")
        elif "Music:" not in post.read_text():
            problems.append(f"{name}: the video has music, so post.md needs a 'Music:' credit line")
    if "video" in parts:
        vd = folder / "video"
        for f in ("script.md", "thumbnail.png"):
            if not (vd / f).exists():
                problems.append(f"{name}: parts names video but video/{f} is missing")
        if not list(vd.glob("*.mp4")):
            problems.append(f"{name}: parts names video but there is no video/*.mp4")
    for svg in sorted(folder.rglob("*.svg")):
        problems += svg_problems(svg, known)
    for png in sorted(folder.glob("*.png")):
        if not png.with_suffix(".svg").exists() and png.name != "thumbnail.png":
            notes.append(f"{name}: note, {png.name} has no SVG source")
    return problems, notes


def media_sizes():
    problems, notes, total = [], [], 0
    limit = CONFIG["max_video_mb"]
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or ".git" in p.relative_to(ROOT).parts or p.suffix.lower() not in MEDIA_SUFFIXES:
            continue
        size = p.stat().st_size
        total += size
        rel = p.relative_to(ROOT)
        if size >= limit * MB:
            problems.append(f"{rel}: {size / MB:.1f} MB; every file must be under {limit} MB")
        if p.suffix.lower() in VIDEO_SUFFIXES:
            notes.append(f"{rel}: {size / MB:.1f} MB")
    notes.append(f"all media together: {total / MB:.1f} MB")
    return problems, notes


def forbidden_names():
    names = os.environ.get("MEDIA_FORBIDDEN_NAMES", "").split(",")
    local = Path(__file__).parent / "forbidden-names.local.txt"
    if local.exists():
        names += local.read_text().splitlines()
    return [re.sub(r"\s+", " ", n.strip()) for n in names if n.strip() and not n.strip().startswith("#")]


def public_files():
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT).parts
        if p.is_file() and p.suffix in TEXT_SUFFIXES and rel[0] not in ("tools", ".github", ".git"):
            yield p


def plain_versions(text, suffix):
    """The text as written and, for .svg and .html, with tags turned into spaces; entities decoded
    and runs of white space collapsed. Used with joined_versions to look for forbidden names."""
    versions = [html.unescape(text)]
    if suffix in (".svg", ".html"):
        versions.append(html.unescape(re.sub(r"<[^>]+>", " ", text)))
    return [re.sub(r"\s+", " ", v) for v in versions]


def check_public_text(names):
    problems = []
    marks = CONFIG["forbidden_marks"]["phrases"]
    marks_any_case = CONFIG["forbidden_marks"].get("phrases_any_case", [])
    patterns = [re.compile(p, re.I) for p in CONFIG["forbidden_patterns"]["patterns"]]
    for p in public_files():
        text = p.read_text()
        versions = plain_versions(text, p.suffix)
        rel = p.relative_to(ROOT)
        if re.search("[\U0001D400-\U0001D7FF]", text):
            problems.append(f"{rel}: Unicode look-alike letters found; use plain text or real bold")
        for mark in marks:
            if any(re.search(r"(?<!\w)" + re.escape(mark) + r"(?!\w)", v) for v in versions):
                problems.append(f"{rel}: the mark '{mark}' says this is not meant to be public")
        for mark in marks_any_case:
            if any(re.search(r"(?<!\w)" + re.escape(mark) + r"(?!\w)", v, re.I) for v in versions):
                problems.append(f"{rel}: the mark '{mark}' says this is not meant to be public")
        for pat in patterns:
            if any(pat.search(v) for v in versions):
                problems.append(f"{rel}: a local folder path or a secret matches the pattern {pat.pattern}")
        if name_found(names, versions + joined_versions(text, p.suffix)):
            problems.append(f"{rel}: a name from the forbidden list appears (clients and employers are never named)")
    return problems


INLINE_TAGS = {"b", "i", "em", "strong", "span", "a", "code", "u", "s", "small", "sub", "sup", "mark", "abbr", "tspan"}
POSITION_ATTR = re.compile(r"\s(x|y|dx|dy)\s*=", re.I)
TAG = re.compile(r"<\s*/?\s*([A-Za-z][\w:-]*)([^>]*)>")


def _tag_gap(m):
    """Remove an inline tag with no gap; turn any other tag (a paragraph, a line break, a list item,
    a table cell, an SVG <text> or a <tspan> placed at its own x/y/dx/dy position) into a space."""
    name, attrs = m.group(1).lower().split(":")[-1], m.group(2)
    if name in INLINE_TAGS and not (name == "tspan" and POSITION_ATTR.search(attrs)):
        return ""
    return " "


def joined_versions(text, suffix):
    """The visible text with inline markup removed and NOT replaced by a space, so a name split
    across inline elements (<b>Exam</b>ple, **Exam**ple, `Exam`ple) is still found. Tags are
    handled the same way in .html, .svg and .md files (Markdown may hold inline HTML). Block
    boundaries (paragraphs, line breaks, list items, cells, positioned SVG text) stay spaces."""
    out = []
    if suffix in (".svg", ".html"):
        out.append(html.unescape(TAG.sub(_tag_gap, text)))
    # Markdown: inline HTML tags are handled as above, then inline markers go; line breaks stay
    # as spaces (collapsed below).
    base = TAG.sub(_tag_gap, text) if suffix == ".md" else text
    out.append(html.unescape(re.sub(r"[*_`~]", "", base)))
    return [re.sub(r"\s+", " ", v) for v in out]


def name_pattern(name):
    """One forbidden name as a pattern: its words may be separated by any run of spaces, hyphens,
    underscores or dots, and capitals are ignored. Used both to find and to redact a name."""
    words = [re.escape(w) for w in re.split(r"[\s\-_.]+", name) if w]
    return re.compile(r"(?<![^\W_])" + r"[\s\-_.]+".join(words) + r"(?![^\W_])", re.I)


def name_found(names, versions):
    for name in names:
        pattern = name_pattern(name)
        if any(pattern.search(v) for v in versions):
            return True
    return False


def check_names_everywhere(names):
    """Forbidden names in file and folder names anywhere, and in the text of tools/ and .github/."""
    problems = []
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT)
        if ".git" in rel.parts or "__pycache__" in rel.parts:
            continue
        if name_found(names, [re.sub(r"[-_.]", " ", str(rel)), str(rel)]):
            problems.append(f"{rel}: a name from the forbidden list appears in this file or folder name")
    for p in tool_files():
        text = p.read_text()
        if name_found(names, [re.sub(r"\s+", " ", text)] + joined_versions(text, p.suffix)):
            problems.append(f"{p.relative_to(ROOT)}: a name from the forbidden list appears (clients and employers are never named)")
    return problems


def redact(line, names):
    """Replace every forbidden name in a line the checker is about to print. If the line still
    holds a name once markup is removed (for example `status: **Exam**ple`), the name cannot be
    cut out on its own, so everything after the file or folder name is hidden (or the whole line,
    if the file or folder name itself holds it)."""
    for name in sorted(names, key=len, reverse=True):
        line = re.sub(r"[\s\-_.]+".join(re.escape(w) for w in re.split(r"[\s\-_.]+", name) if w),
                      "[redacted]", line, flags=re.I)
    if names and name_found(names, joined_versions(line, ".md")):
        prefix = line.partition(": ")[0]
        if prefix != line and not name_found(names, [prefix] + joined_versions(prefix, ".md")):
            return f"{prefix}: [redacted] (this line held a forbidden name split by markup, so it is hidden)"
        return "[redacted] (this line held a forbidden name split by markup, so it is hidden)"
    return line


def tool_files():
    """Files in tools/ and .github/, scanned for local paths, secrets and forbidden names (not the marks)."""
    for top in ("tools", ".github"):
        base = ROOT / top
        for p in sorted(base.rglob("*")) if base.exists() else []:
            if (p.is_file() and p.suffix in TOOL_SUFFIXES | TEXT_SUFFIXES
                    and p != ROOT / "tools" / "check-config.json"
                    and p != ROOT / "tools" / "forbidden-names.local.txt"
                    and "__pycache__" not in p.parts):
                yield p


def check_tool_files():
    problems = []
    patterns = [re.compile(p, re.I) for p in CONFIG["forbidden_patterns"]["patterns"]]
    for p in tool_files():
        text = p.read_text()
        for pat in patterns:
            if pat.search(text):
                problems.append(f"{p.relative_to(ROOT)}: a local folder path or a secret matches the pattern {pat.pattern}")
    return problems


def names_required():
    if "--require-names" in sys.argv[1:]:
        return True
    return os.environ.get("GITHUB_EVENT_NAME") == "push" and os.environ.get("GITHUB_REF") == "refs/heads/main"


def main():
    names = forbidden_names()
    known = token_names()
    problems = []
    if not names:
        msg = "names check skipped: set MEDIA_FORBIDDEN_NAMES or create tools/forbidden-names.local.txt"
        if names_required():
            problems.append("the forbidden-names list is empty, so the names check cannot run; on main it must (set the MEDIA_FORBIDDEN_NAMES secret)")
        else:
            print(f"::warning::{msg}" if os.environ.get("CI") else f"note: {msg}")
    pieces = ROOT / "pieces"
    for folder in sorted(pieces.iterdir()) if pieces.exists() else []:
        if folder.is_dir():
            p, notes = check_piece(folder, known, names)
            problems += p
            for line in notes:
                print(redact(line, names))
    p, notes = media_sizes()
    problems += p
    for line in notes:
        print(redact(line, names))
    problems += check_public_text(names)
    problems += check_tool_files()
    problems += check_names_everywhere(names)
    problems = list(dict.fromkeys(redact(p, names) for p in problems))
    for p in problems:
        print("FAIL", p)
    print("all checks passed" if not problems else f"{len(problems)} problem(s)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
