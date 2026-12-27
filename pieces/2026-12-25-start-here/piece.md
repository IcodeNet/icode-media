---
title: Start here: free AI engineering courses and tools I built
date: 2026-12-25
audience: Readers of the newsletter Becoming a Better Developer who visit the owner's LinkedIn profile, and hiring managers for senior or staff AI engineer roles
platforms: [LinkedIn]
status: published
parts: [article, cover, post]
published: 2026-12-27
published_urls: [https://lnkd.in/p/dPUnDqMV]
music: none
voice: none
---

# Start here

A LinkedIn article for the owner's personal profile, to pin in its Featured section. **It is written in the owner's own voice, so it uses "I"** (rule 2 of [AGENTS.md](../../AGENTS.md) allows this for pieces made for his personal profile). One idea: six free projects on GitHub form one learning path, and they are the proof behind the newsletter. The reader's next step is to start one course, subscribe to the newsletter or, for a hiring manager, send a message on LinkedIn.

- Article: [article.md](article.md), about 640 words, with the header block used by the newsletter and one `[IMAGE 1]` placeholder for the path diagram
- Cover: [cover.svg](cover.svg) rendered to [cover.png](cover.png), 1920 × 1080
- Diagram: [path.svg](path.svg) rendered to [path.png](path.png), 1920 × 1080: the six steps as a left-to-right journey
- Post: [post.md](post.md), the short LinkedIn post that shares the article

## Facts checked

Each claim about a project was checked on 25 December 2026 against its README, fetched from raw.githubusercontent.com without logging in (so each repository is public):

- Homer AI (`main`): a small GPT-style model built from scratch on Homer's Greek, runs on a laptop with no graphics card, and Claude calls it through an MCP server.
- Prompt engineering with local models (`main`): free local models through Ollama, no account or API key, and a lesson on measuring a prompt.
- LangChain and LangGraph (`main`): 16 lessons, from a first model call to a capstone support agent with human approval. Free and public, not open source.
- AI Agents and Evals (`main`): TypeScript, golden datasets, an LLM judge calibrated against human labels, and tracing.
- iCode Bitesize (`main`): labs of 15 to 30 minutes, including a first eval, tracing an agent in Langfuse, an MCP tool in 50 lines and redacting personal data. The repository has a fifth lab (writing a CLAUDE.md file) that the article does not list.
- Engineering Intelligence Platform (`master`): MIT licence, "rules decide while AI only advises", rollout starts advisory-only.

Re-check these if any README changes before publishing.

## Before publishing

- **Status is draft.** The owner reviews, merges and publishes it himself.
- **Link:** replace the `LINK` line in [post.md](post.md) with the article's link once it is live.
- **LinkedIn images:** upload [cover.png](cover.png) as the article cover and [path.png](path.png) at `[IMAGE 1]`.
- **Newsletter day:** the article says the newsletter comes out every Thursday; change it if the day changes.
- **Licence wording:** only the Engineering Intelligence Platform is called open source; the LangChain and LangGraph course and the prompt engineering course are free to use but may not be copied or republished.
