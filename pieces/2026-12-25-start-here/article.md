---
title: Start here: free AI engineering courses and tools I built
subtitle: Six free, public projects on GitHub, in the order I would take them. Build a model, prompt it and measure it, build an agent, test it, trace and protect it, then review changes with evidence.
seo_title: Start here: a free path into AI engineering
seo_description: Six free AI engineering courses and tools on GitHub, from building a small model on a laptop to testing agents with evals and reviewing pull requests with evidence.
cover: cover.png
images: [path.png]
proof: https://github.com/IcodeNet/langchain-langgraph-course
---

# Start here: free AI engineering courses and tools I built

I build AI that people can check, after more than 20 years building software in fintech, banking, Formula One and utilities. This page puts the proof in one place: six free projects, in the order I would take them. If you have come here from my newsletter, Becoming a Better Developer, this is the work behind it.

What I build today: assistants that give grounded answers (answers taken from real sources, with the source shown), evals (automatic tests of an AI feature's answers), agents (programs that use a language model to decide what to do next) and MCP tools. MCP, the Model Context Protocol, is a standard way to give AI apps tools.

Everything below is free and public on GitHub. The courses run on your own computer with no paid account, and they come with tests, so you can see that your code works instead of taking my word for it.

[IMAGE 1: The learning path from left to right: build a model, prompt and measure, build an agent, test the agent, trace and protect it, review changes with evidence.]

## The path, step by step

### 1. Build a model: Homer AI

Build a small GPT-style model (the same kind of design as the models behind chat assistants, at a tiny size) from scratch on a laptop, trained on Homer's Greek. Then let Claude, Anthropic's AI assistant, call your model through MCP. No graphics card needed.

https://github.com/IcodeNet/homer-ai

### 2. Prompt and measure: Prompt engineering with local models

Measure which prompt is better instead of guessing. You use free models that run on your own computer through Ollama (a free tool that runs models locally), with no account and no API key (the secret a paid model provider uses to bill you).

https://github.com/IcodeNet/icode-course-prompt-engineering

### 3. Build an agent: LangChain and LangGraph

Go from a first model call to a tested support agent that waits for a person's approval, in 16 lessons of Python. LangChain gives every model the same interface; LangGraph runs an agent as a graph, a set of steps joined by arrows, that can pause and carry on later.

https://github.com/IcodeNet/langchain-langgraph-course

### 4. Test the agent: AI Agents and Evals

Build an agent in TypeScript and test it with golden sets (questions with trusted answers), AI judges (a model that grades answers against written rules, checked against people's own grades) and tracing (a record of every step the agent took).

https://github.com/IcodeNet/icode-course-agents-evals

### 5. Trace and protect it: iCode Bitesize

Labs of 15 to 30 minutes each: your first eval, tracing an agent, an MCP tool in 50 lines, and removing personal data before it reaches a model. Take them in any order.

https://github.com/IcodeNet/icode-bitesize

### 6. Review changes with evidence: Engineering Intelligence Platform

Open-source review of pull requests (a pull request is a proposed change to code that a team reviews before it goes in), with evidence from every run. AI advises and rules decide: fixed, written rules settle whether a change can merge, and the AI's comments are advice only. The code is under the MIT licence, a short licence that lets anyone use it.

https://github.com/IcodeNet/icode-engineering-intelligence-platform

## Next: the forward deployed AI engineer track

A forward deployed engineer works inside a customer's business and builds AI that its own staff then run. These eight free courses teach that job, in order. Each course opens with what it builds and why, and ends with an advanced capstone: a portfolio project in its own repository that you can show an employer, linked below. Seven of the eight courses are complete. Data pipelines for AI has its first seven modules ready; its last two, reconciliation and the capstone, are labelled "Coming next".

1. Production Python for AI engineers: typed, tested Python that a customer's team can keep running. You build a hotel maintenance log.
   https://github.com/IcodeNet/icode-course-fde-python
   Portfolio project: https://github.com/IcodeNet/icode-hotel-ops-log
2. Calling frontier models (the largest hosted models, such as Claude and GPT) in production: replies you can check, within a deadline and a budget, using the Anthropic and OpenAI SDKs (their official code libraries). You build a hotel guest message assistant.
   https://github.com/IcodeNet/icode-course-fde-models
   Portfolio project: https://github.com/IcodeNet/icode-hotel-guest-assistant
3. MCP servers and agent skills for customer systems: an agent that proposes changes and waits for a person to approve them. You build a logistics depot coordinator.
   https://github.com/IcodeNet/icode-course-fde-agents
   Portfolio project: https://github.com/IcodeNet/icode-logistics-depot-coordinator
4. Retrieval in the enterprise: search that only ever shows a person the documents they are allowed to see. You build a council policy search.
   https://github.com/IcodeNet/icode-course-fde-retrieval
   Portfolio project: https://github.com/IcodeNet/icode-council-policy-search
5. Eval gates and production monitoring: tests that block a bad release, and tracing once it is live. You build a quality gate for a logistics firm.
   https://github.com/IcodeNet/icode-course-fde-evals
   Portfolio project: https://github.com/IcodeNet/icode-logistics-quality-gate
6. Data pipelines for AI: files that arrive messy, checked against a written data contract (an agreed list of the columns, types and rules a file must meet) before anything reads them. You build an invoice auditor (Coming next: its capstone module).
   https://github.com/IcodeNet/icode-course-fde-data
   Portfolio project: https://github.com/IcodeNet/icode-logistics-invoice-auditor
7. Ship it in the customer's environment: containers (a packaged app that runs the same way on any machine), settings and health checks that the customer's IT team will accept. You build a law firm's intake assistant.
   https://github.com/IcodeNet/icode-course-fde-ship
   Portfolio project: https://github.com/IcodeNet/icode-law-intake-assistant
8. The field engagement capstone: a whole engagement from the first interview to handing the system over. You build a travel supplier contract extractor.
   https://github.com/IcodeNet/icode-course-fde-capstone
   Portfolio project: https://github.com/IcodeNet/icode-travel-supplier-extractor

## The Forward Deployed newsletter

My second newsletter, Forward Deployed, starts on Saturday 2 January 2027. It comes out every Tuesday and Saturday at 08:00 UK time, and the first run is ten editions, to Tuesday 2 February.

Its goal is to teach the forward deployed engineer's job in technical depth, one part per edition: finding the real problem, building on the customer's own systems and data, taking it into production, and staying until the customer's team has adopted it. It is more technical than Becoming a Better Developer, with short Python snippets, and every customer in it is fictional and labelled so. The editions link to the courses that teach their topics, so the newsletter and the track follow the same path.

## Where to start

New to AI? Start with Homer AI, to see how a model works inside, or with prompt engineering, to get reliable answers from a model this week.

Building agents? Take LangChain and LangGraph, then AI Agents and Evals, so you can prove your agent does what you meant.

Want to build AI inside other companies' businesses? Take the forward deployed track in order, starting with Production Python for AI engineers.

Leading a team? Try the Engineering Intelligence Platform on one repository. It starts in advisory mode: it comments on pull requests and blocks nothing until you choose.

## Keep in touch

I write Becoming a Better Developer every Thursday. You can subscribe here:

https://www.linkedin.com/newsletters/becoming-a-better-developer-7538647444075712513/

You can subscribe to Forward Deployed from my LinkedIn profile from Wednesday 30 December, ahead of the first edition.

I am also looking for my next senior or staff AI engineer role, with a team that ships AI people can trust. If that sounds like your team, a message here on LinkedIn is very welcome. And if one of these courses helps you, I would like to hear which one.
