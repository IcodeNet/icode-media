---
title: Eunomia: how it is engineered
date: 2026-11-04
audience: Hiring managers and engineering leaders
platforms: [LinkedIn, YouTube]
status: draft
parts: [post, video]
music: "Inspired" by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0
voice: Kokoro bf_emma (AI-generated)
length: 1:42
---

# Eunomia: how it is engineered

The engineering cut: the deterministic ten-step control loop, the developer view, OpenTelemetry traces in Langfuse, 802 tests in under 20 seconds and the continuous-integration stages, the eval release gate, signed alerts, one call path for OpenAI, Azure and local models, design tokens, and written decision records. Test figures were measured on 4 Nov 2026 on a clean checkout.

- Video: [video/eunomia-hiring.mp4](video/eunomia-hiring.mp4), 1920 × 1080, 1:42
- Script: [video/script.md](video/script.md)
- Thumbnail: [video/thumbnail.png](video/thumbnail.png), a frame of the close card
- Posts: [post.md](post.md)
- Made with iCode's narrated-video pipeline (scripted scenes filmed in the running product, the narration voice, then assembly with music). Imported into this repository on 22 Dec 2026.

## Before publishing

- **Filmed on 4 Nov 2026.** Some improvements made after filming are not in this cut. On 6 Nov the owner chose to wait for more features and re-film, so check this cut is still the one to publish.
- **Figures on screen were measured on 4 Nov 2026** (for example the eval gate catching 18 wrong figures and blocking the release). They are shown honestly as that day's result; re-measure before any re-film.
- **Data:** every customer, account and bank on screen is fictional (for example "Alex Morgan", "Northfield Bank", "Harborview Savings"); the close card says "Fictional customer and data".
- **Terms to explain in posts:** an *eval* is an automatic test of an AI feature's answers; *Langfuse* is an open-source tool that records each step an AI feature takes (a *trace*); the *FSCS* is the UK scheme that protects savings if a bank fails.
