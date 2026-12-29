# icode-media

iCode's marketing pieces for every platform: videos, articles, covers and the short posts that share them, each reviewed before it is published.

iCode.net Limited is an AI agency: a team assembled for each project, helping businesses from small firms to councils, law firms and hotels build AI they can trust, with a focus on testing, evals (automatic tests of an AI feature's answers) and training. Website: [icode.net](https://icode.net). Contact: byron@icode.net.

## What is in a piece

Each piece is one folder, `pieces/YYYY-MM-DD-slug/`, modelled on an edition of the Icode-newsletter (iCode's weekly newsletter repository): cover, article, post and video together.

```
pieces/2026-12-22-example/
  piece.md        header block (title, date, audience, platforms, status, parts, music, voice) and notes for the reviewer
  article.md      the article, if the piece has one
  cover.svg       the cover, drawn with iCode design-token colours
  cover.png       the cover rendered by tools/render.py
  post.md         one short post per platform (LinkedIn, YouTube, icode.net and so on), ready to paste
  video/
    script.md     the narration as readable text, scene by scene
    thumbnail.png the video's thumbnail
    *.vtt / *.srt captions, where they exist
    <slug>.mp4    the video, or several cuts (for example a 90-second cut and a 3-minute YouTube cut), each under 100 MB
```

The `parts` field in `piece.md` says which of article, cover, post and video a piece has; the checks then make sure those files exist. The full layout and the header fields are in [docs/style-guide.md](docs/style-guide.md).

## How to add a piece

1. Create a branch and a folder `pieces/YYYY-MM-DD-slug/` (the date the piece is made or goes out; a short slug in lower-case words joined by hyphens).
2. Add `piece.md` with its header block, then the parts it needs. Keep every video under 100 MB.
3. Read every text file and look at stills of the video (about one frame every 15 seconds) for anything that must not be public: client or employer names, personal data, secrets, local folder paths, unbuilt features shown as done.
4. Run `python3 tools/render.py` (covers and diagrams) and `python3 tools/check.py` (the automatic checks).
5. Open a pull request and add the piece to the list below.

## The review rule

Every piece is a pull request with an **independent review**: the agent or person who made it never approves it. The review checks the [style guide](docs/style-guide.md), the facts and figures, the names, the stills and the plain-English rule (every term and number explained). **The owner merges the piece and publishes it himself** on each platform; nothing here posts anywhere on its own. After a piece goes out, a small follow-up pull request sets `status: published` and records `published_urls`.

Rules for agents: [AGENTS.md](AGENTS.md).

## Pieces

| Date | Piece | Audience | Video | Status |
| --- | --- | --- | --- | --- |
| 4 Nov 2026 | [Eunomia: a savings concierge you can stand behind](pieces/2026-11-04-eunomia-platforms/piece.md) | Platforms buying it | 2:23, 12.9 MB | draft |
| 4 Nov 2026 | [Eunomia: every answer checked](pieces/2026-11-04-eunomia-investors/piece.md) | Investors | 2:17, 13.8 MB | draft |
| 4 Nov 2026 | [Meet Eunomia (investors teaser)](pieces/2026-11-04-eunomia-investors-teaser/piece.md) | Investors | 1:09, 7.7 MB | draft |
| 4 Nov 2026 | [Eunomia: how it is engineered](pieces/2026-11-04-eunomia-hiring/piece.md) | Hiring managers | 1:42, 9.7 MB | draft |
| 4 Nov 2026 | [Eunomia sample: chat, observability, tracing](pieces/2026-11-04-eunomia-sample/piece.md) | Anyone (silent) | 1:10, 5.6 MB | draft |
| 23 Nov 2026 | [How a computer picks my next film: the dot product](pieces/2026-11-23-dot-product/piece.md) | Learners | 1:36, 9.2 MB | draft |
| 23 Nov 2026 | [Why bigger isn't better: cosine similarity](pieces/2026-11-23-cosine-similarity/piece.md) | Learners | 1:07, 5.0 MB | draft |
| 24 Nov 2026 | [Why train your own LLM? Homer AI overview](pieces/2026-11-24-homer-ai-overview/piece.md) | AI leaders, developers | 1:42, 11.1 MB | draft |
| 23 Dec 2026 | [Build your first AI agent in Python, free: the LangChain and LangGraph course](pieces/2026-12-23-langchain-langgraph-course/piece.md) (video, article, cover, posts) | Python developers new to agents | 1:28, 13.6 MB and 3:02, 20.7 MB | draft |
| 25 Dec 2026 | [Start here: free AI engineering courses and tools I built](pieces/2026-12-25-start-here/piece.md) (article, cover, path diagram, post; for the owner's personal LinkedIn profile, in his voice) | Newsletter readers and hiring managers | none | [published](https://lnkd.in/p/dPUnDqMV) 27 Dec 2026; update for the forward deployed courses and newsletter 29 Dec 2026 |

Eunomia is iCode's governed AI assistant; these cuts show its savings concierge with fictional customers and data. Homer AI is a free course that builds a small language model from scratch. The LangChain and LangGraph piece is the first made for this repository: a 90-second and a 3-minute cut, and a LinkedIn article, about iCode's free course for building AI agents in Python. "Start here" is a LinkedIn article for the owner's Featured section that lists six free courses and tools as one learning path. The dot product and cosine similarity videos are episodes 1 and 2 of a "Learning AI" series.

### Made elsewhere (references only, no files here yet)

| Date | Piece | Status | Where it lives |
| --- | --- | --- | --- |
| 1 Dec 2026 | Azure AI Search course: video and article | published on LinkedIn: https://lnkd.in/p/eSq5Q6DH | kept in iCode's internal workspace |
| 7 Dec 2026 | "Confidence in every change: EIP for engineering leaders" (EIP is iCode's Engineering Intelligence Platform, which analyses a codebase): video and article | not yet published, waiting for features to ship | kept in iCode's internal workspace |

## Tools

- `python3 tools/check.py`: the automatic checks (header fields, the parts each piece names, video sizes under 100 MB, music credits, SVG colours, and no look-alike letters, private marks, local paths, secrets or forbidden names in any public text file; local paths, secrets and forbidden names in `tools/` and `.github/` too). Forbidden client and employer names are never written here: they come from the `MEDIA_FORBIDDEN_NAMES` GitHub secret, or from `tools/forbidden-names.local.txt` on your own computer (ignored by git). The names check runs only when `MEDIA_FORBIDDEN_NAMES` or the local file is present; otherwise it is skipped with a note (a warning on pull requests), and on a push to `main` the checks fail instead. You do not need a local list to open a pull request: the GitHub secret covers it.
- `python3 -m unittest discover -s tools -p 'test_*.py'`: tests that the checks catch what they should. On a push to `main` (or with `--require-names`), an empty forbidden-names list fails the checks, so a green tick on `main` always means the names were checked; pull requests only warn.
- `python3 tools/render.py`: renders cover and diagram SVGs to PNG with the iCode design tokens (`design/tokens/`). Needs `rsvg-convert` and the Inter font.

## Licence

© iCode.net Limited. All rights reserved. You may watch, read and share the pieces by linking to them; you may not copy, re-upload or re-publish them, or any part of them, without permission. See [LICENSE](LICENSE). Music and other third-party material keep their own licences and are credited in each piece.
