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

- Article: [article.md](article.md), about 1,150 words, with the header block used by the newsletter and one `[IMAGE 1]` placeholder for the path diagram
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

Checked again on 29 December 2026, for the update below:

- The eight forward deployed courses are public, and each README links its capstone portfolio repository: hotel operations log, hotel guest assistant, logistics depot coordinator, council policy search, logistics quality gate, logistics invoice auditor, law firm intake assistant and travel supplier extractor. All eight repositories are public. Seven courses are complete (every lesson written, the capstone the last module). Data pipelines for AI (`icode-course-fde-data`) is not yet: its README marks Module 7 (reconciliation and personal data) and Module 8 (the capstone) as coming soon, and its course outline stops at Module 6. Re-check it, and drop the "coming next" wording in the article, once both modules are in.
- The Forward Deployed newsletter (IcodeNet/icode-newsletter, `forward-deployed/README.md`): every Tuesday and Saturday at 08:00 UK time, ten editions from Saturday 2 January 2027 to Tuesday 2 February 2027, more technical, fictional and labelled customers.

Re-check these if any README changes before publishing.

## Before publishing

- **Update of 29 Dec 2026:** the article now says the forward deployed courses are published, links each course's portfolio project, and announces the Forward Deployed newsletter, its goal and its start date (Saturday 2 January 2027). The article is already live, so the owner edits it on LinkedIn (open the article, choose **Edit**, paste the changed sections, then **Save**). The article says readers can subscribe from Wednesday 30 December, when the newsletter is created on LinkedIn; once it exists, its subscribe link can replace "from my LinkedIn profile". When course 6 is complete, change its "coming next" lines.

- **Status is published** (27 Dec 2026, https://lnkd.in/p/dPUnDqMV).
- **Link:** [post.md](post.md) carries the published article link.
- **LinkedIn images:** upload [cover.png](cover.png) as the article cover and [path.png](path.png) at `[IMAGE 1]`.
- **Newsletter day:** the article says the newsletter comes out every Thursday; change it if the day changes.
- **Licence wording:** only the Engineering Intelligence Platform is called open source; the LangChain and LangGraph course and the prompt engineering course are free to use but may not be copied or republished.
