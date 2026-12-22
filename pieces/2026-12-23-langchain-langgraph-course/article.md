---
title: Build your first AI agent in Python, free, with tests that prove it works
subtitle: Our LangChain and LangGraph course takes a Python developer from a first model call to a support agent that waits for a person before a large refund. It runs on a free local model.
seo_title: Build your first AI agent in Python: a free course
seo_description: A free, hands-on course for Python developers who have never built an AI agent. Sixteen lessons in LangChain and LangGraph, a free local model through Ollama, and real tests that pass with no API key.
cover: cover.png
images: [images/1-course-home.png, images/2-lesson-beside-your-code.png, images/3-check-question.png, images/5-capstone.png, images/4-tests-passing.png]
proof: https://github.com/IcodeNet/langchain-langgraph-course
---

# Build your first AI agent in Python, free, with tests that prove it works

If you write Python but have never built an AI agent, the hard part is not the first demo. The hard part is knowing that the agent does what you meant, every time, including the times it should stop and ask a person.

That is the one idea behind our free LangChain and LangGraph course: build an agent the way you build any software you trust, one tested piece at a time.

An AI agent, in plain words, is a program that uses a large language model (an LLM, the kind of model behind chat assistants) to decide what to do next: answer, look something up, call one of your functions, or hand over to a person.

## Who it is for

The course is for developers who are comfortable in Python and new to agents. You need no machine-learning background, no graphics card and no paid account.

It teaches two libraries. LangChain gives every model the same interface and builds agents. LangGraph runs an agent as a graph, a set of steps joined by arrows, that can pause, save where it is and carry on later.

[IMAGE 1: The course home in Icode Workshop: sixteen lessons in order, each with a circle that fills in as you finish it.]

## What you build, lesson by lesson

Lessons 1 to 7 use LangChain. You make a first model call, stream an answer (show it word by word as it is written), and get structured output back as a checked Python object. Then a model calls a Python function of yours (a tool), you build a first agent, add guardrails (rules that check what goes in and out, such as masking personal data), and answer questions from your own documents. That is RAG, retrieval-augmented generation: find the passages that match a question, then answer from them.

Lessons 8 to 12 move to LangGraph. You add memory, a person in the loop (the graph pauses before a risky step and carries on with the person's decision), a supervisor (an agent that hands each request to the right helper) with two specialist agents, and tools from an MCP server. MCP, the Model Context Protocol, is a standard way to plug tools into an agent.

Lessons 13 to 15 get it ready for real use: evaluation against a golden set (questions with known good answers), tracing (a record of every step the agent took) with personal data hidden, and running the agent as a service (a small web program that answers requests) on your laptop.

Each lesson sits beside your own copy of the code. You read on the left and write on the right.

[IMAGE 2: Lesson 4, Tools and tool calling: the lesson on the left, and the workbench with the starter code and a Run tests button on the right.]

Check questions come before the explanation, so you commit to an answer first and then read why it is right.

[IMAGE 3: A check question in lesson 4, answered, with the explanation that a model only writes messages and your program runs the tool.]

## The capstone: a refund that waits for a person

Lesson 16 puts it all together: one support agent for a fictional shop. It answers policy questions from the shop's documents, looks up a customer's own orders with tools, remembers customers between conversations, stops itself if it goes round in circles, and pauses for a person before a large refund.

The rules are proved by tests, not described in a slide. A full refund of £50 or less is paid at once. One penny over, £50.01, and the agent waits for a person to approve it, and pays nothing until then. A part refund always waits, however small, because a small model can easily write 75 pence when it meant £75.

[IMAGE 4: Lesson 16, the capstone: the support agent you build from the earlier lessons, beside the starter code that wires it together.]

## Free to run, with real tests

The lessons use a free model on your own computer through Ollama, a free tool that runs models locally. There is no account, no API key (the secret a paid model provider gives you to bill your calls) and no charge per call. A paid provider is optional, always labelled with its cost, and never needed to finish.

Every hands-on step starts with tests that fail. The tests use fake models that return answers written in advance, so they need no network and fail only when your code is wrong. Write the code, run the tests again, and the step turns green. In the capstone, 97 tests pass on the finished agent.

[IMAGE 5: A step's tests passing in Icode Workshop: the Test results panel says Tests passing.]

The course runs in Icode Workshop, our course engine: reset your code to the starter (the unfinished code each step begins with) with a backup kept, or compare it with the solution side by side.

## Start the course

The course is free and public on GitHub. Clone it, run two commands, and the Workshop opens in your browser, or open it in a GitHub codespace (a cloud workspace under your own GitHub account).

https://github.com/IcodeNet/langchain-langgraph-course

You may use it and follow it for free, on your own or with colleagues. Please do not copy or republish its lessons; the licence in the repository says exactly what is allowed.

## Liked the course? We run it as a workshop for your team

The iCode team teaches this course as a two-day training workshop, led by us, on your own machines. For an AI system you already run, our fixed-price AI Engineering Assurance Audit (from £4,500 + VAT, the UK sales tax) checks how it is built, tested and governed, and there is a sample report you can read first. Details are at icode.net/training and icode.net/ai-assurance, or write to byron@icode.net.

The shop, its customers and its orders in the course are fictional.
