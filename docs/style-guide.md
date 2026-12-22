# Style guide

Adapted from the Icode-newsletter style guide for marketing pieces on every platform.

## Who it is for
Each piece names its `audience` in `piece.md`: for example business leaders choosing an AI partner, platforms buying a product, investors, hiring managers, or developers learning a skill. Write for that one reader. Every piece should be useful to them on its own, and show how iCode thinks and works.

## Every piece
- **One idea**, said in the first line of the post and the first seconds of the video.
- **Show, do not claim.** Prefer a real screen, a real test run or a worked example over an adjective. Every figure on screen is measured, dated and re-measured before a re-film.
- **Honest about what exists.** Anything not built yet is labelled "Coming next" on screen and in words. Never "guaranteed".
- **One clear next step** for the reader: try the free course, watch the longer cut, or write to byron@icode.net.
- **Credits** for music and other licensed material, and a note that the narration voice is AI-generated.

## Voice
- British English (organise, behaviour, judgement, licence as a noun), present tense, short sentences.
- iCode speaks as a team: "we", "the team", "iCode". Pieces for the owner's personal profile may use "I", and their `piece.md` says so.
- Experience by sector only: fintech, banking, Formula One, utilities. Never clients, employers, project details or real figures.
- Technical terms are kept and explained in plain English the first time (for example "an eval, an automatic test of an AI feature's answers").
- No invented stories or testimonials. If a personal story would help, leave a marked gap for the owner to fill.

## Formatting
- Platforms have real bold, lists and links where they allow them; use them.
- **No Unicode look-alike letters** (the mathematical bold and italic characters some people paste into posts to fake formatting): search cannot find them and screen readers read them badly. The automatic checks reject them.
- Short paragraphs. In `article.md`: one `#` title, `##` section headings.

## The header block of `piece.md`
The lines between `---` at the top of the file:
- `title`, `date` (matches the folder date), `audience`, `platforms` (for example `[LinkedIn, YouTube]`)
- `status`: `draft`, `in-review`, `approved` (merged, waiting to go out) or `published`
- `parts`: which of `article`, `cover`, `post`, `video` the piece has
- `music`: the credit in full, or `none`
- `voice`: the narration voice, or `none`
- once published: `published` (the date) and `published_urls` (where it went out)

The body of `piece.md` holds short notes for the reviewer and the owner: where the piece came from, how to re-make it, and anything to watch before publishing.

## `post.md`
One `##` heading per platform with the post text under it, ready to paste: LinkedIn (a hook line, two or three short paragraphs, the link, two to four hashtags), YouTube (a description with chapters and credits), and any other platform named in `platforms`. Each post ends with the `Music:` credit when the video has music.

## Videos
- **Narration:** the synthetic British voice Kokoro `bf_emma` for iCode pieces, unless the piece says otherwise.
- **Lengths:** about 90 seconds for LinkedIn and similar, and up to about 3 minutes for YouTube.
- **Files:** 1920 × 1080 MP4, each under 100 MB, in `video/`, with `script.md` (the narration as readable text), `thumbnail.png` and, where they exist, captions (`.vtt` or `.srt`).
- **Close card:** the product or course name, one line, the music credit, "AI-generated voice" and, where data is shown, "Fictional customer and data".
- **Captions** on screen or as a file, so the video works with the sound off.

## Images
- **Cover:** 1920 × 1080, drawn as SVG with colours written as iCode design-token names in double braces (for example `{{accent}}`), rendered to PNG by `python3 tools/render.py`. The look follows icode.net: dark navy glow, faint grid, line-drawn diagrams, large bold type, readable on a phone.
- No stock photos and no AI-generated people. Real tools appear as screenshots with synthetic data only.
- `python3 tools/check.py` checks the header block, the parts each piece names, video sizes, the music credit, SVG colours, and every public text file for look-alike letters, private marks, local paths, secrets and forbidden names; files in `tools/` and `.github/` are checked for local paths and secrets too. In posts, explain every technical term the first time it appears in each platform's text, because each is pasted on its own.
