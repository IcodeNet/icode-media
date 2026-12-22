---
title: Build your first AI agent in Python, free: the LangChain and LangGraph course
date: 2026-12-23
audience: Python developers who have never built an AI agent, and the engineering leads who train them
platforms: [LinkedIn, X, YouTube]
status: draft
parts: [article, cover, post, video]
music: "Inspired" by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0
voice: Kokoro bf_emma, an AI-generated British English female voice from Kokoro, an open text-to-speech model
length: 1:28 (LinkedIn cut) and 3:02 (YouTube cut)
---

# Build your first AI agent in Python, free

The first new icode-media piece: a video in two cuts and a linked article that showcase iCode's free LangChain and LangGraph course (https://github.com/IcodeNet/langchain-langgraph-course, public). One idea: build an agent the way you build any software you trust, one tested piece at a time. The reader's next step is to start the course; the offer is the two-day team workshop and the fixed-price AI Engineering Assurance Audit.

- Article: [article.md](article.md), about 890 words, with the newsletter's header block, `[IMAGE n]` placeholders for LinkedIn and five real screenshots in [images/](images/)
- Cover: [cover.svg](cover.svg) rendered to [cover.png](cover.png), 1920 × 1080; the diagram is the capstone's support graph
- Posts: [post.md](post.md), for LinkedIn, X and YouTube (with the chapter list)
- Video, LinkedIn cut: [video/langchain-course-90s.mp4](video/langchain-course-90s.mp4), 1:28, 1920 × 1080, 13.6 MB, captions [video/langchain-course-90s.srt](video/langchain-course-90s.srt), chapters [video/chapters-90s.txt](video/chapters-90s.txt)
- Video, YouTube cut: [video/langchain-course-3min.mp4](video/langchain-course-3min.mp4), 3:02, 1920 × 1080, 20.7 MB, captions [video/langchain-course-3min.srt](video/langchain-course-3min.srt), chapters [video/chapters-3min.txt](video/chapters-3min.txt)
- Script for both cuts: [video/script.md](video/script.md); thumbnail [video/thumbnail.png](video/thumbnail.png), 1280 × 720

## How it was made

Filmed on 22 December 2026 in the real Icode Workshop running the course at its `main` branch, with a fresh learner state (lessons 1 to 4 marked complete off camera), using iCode's own video pipeline: a scripted browser films each scene, timed to its narration line. Waits for a test run or for pasting the capstone's 1,282-line solution play at four times speed, and in the 90-second cut four scenes are sped up a little more (about 1.1 to 2 times) so the cut stays near 90 seconds. Any local folder in the page is replaced with plain words before filming, and the Workshop's reset confirmation is shown as a box in the Workshop's own style with its real message, so no browser window or local address is on screen. Audio: narration at the front, the music ducked under it, normalised to −16 LUFS (the loudness web players expect). Video: H.264 with AAC sound.

Every figure on screen was measured on the day: the capstone's 97 tests passing on the solution, the £50.00 limit and the £50.01 test (`test_a_full_refund_one_penny_over_the_limit_waits_for_a_person` in lesson 16's `test_main.py`). Re-measure before a re-film if the course changes.

## Before publishing

- **Status is draft.** The owner reviews, merges and publishes it himself.
- **Links:** replace each `[link]` in [post.md](post.md) once the article and the YouTube video are live. The article links only to the public course repository and to icode.net.
- **LinkedIn images:** LinkedIn articles take PNG or JPG; upload the files in [images/](images/) at the `[IMAGE n]` places, in the order of the `images:` list in the article's header.
- **Fictional data:** the shop, its customers and orders are made up for the course; the close card and the article say so.
- **Licence wording:** the course is "free, public on GitHub", never "open source"; the article asks readers not to copy or republish it.
