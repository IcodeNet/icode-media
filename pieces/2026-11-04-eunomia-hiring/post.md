# Posts: Eunomia: how it is engineered

Drafts for the owner to edit and publish. Each platform's text explains its technical terms the first time they appear, so each can be pasted on its own. Replace [link] with the video's address once it is uploaded.

## LinkedIn

Rules decide what happens. An AI model is a tool the rules may call, never the one in charge.

This is how Eunomia, iCode's savings concierge (an assistant that answers customers' questions about their savings), is engineered. Every answer runs a fixed ten-step control loop (the same checked steps, in the same order, for every answer). Each step is recorded in Langfuse (an open-source tool that records each step an AI feature takes, called a trace), through OpenTelemetry (an open standard for recording what software does). 802 tests run in under 20 seconds (measured 4 Nov 2026), and evals (automatic tests of the answers) must pass before any release that changes behaviour.

Every new failure becomes an eval before it is fixed.

Every customer, account and balance shown is fictional; the eval and test results are real, measured on 4 Nov 2026.

Watch: [link]

Questions or a demo: byron@icode.net

#SoftwareEngineering #AIEngineering #Evals

Music: "Inspired" by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Narration: AI-generated voice (Kokoro-82M, voice bf_emma).

## YouTube

Eunomia: how it is engineered

For hiring managers and engineering leaders: the engineering behind Eunomia, iCode's savings assistant.

- A fixed ten-step control loop (the same checked steps, in the same order, for every answer); rules decide, and an AI model is only a tool the rules may call.
- A developer view (a screen for the team) shows each answer as it ran: the decision, the tool used and each step's timing.
- Every step is recorded in Langfuse (an open-source tool that records each step an AI feature takes, called a trace), through OpenTelemetry (an open standard for recording what software does).
- 802 tests run in under 20 seconds (measured 4 Nov 2026). Every change also goes through automatic checks on GitHub: type checks, browser tests, outside-in tests that only use the web interface, and container builds.
- Before any release, an eval release gate (automatic tests of the answers that block a release if any figure is wrong).
- In live use, a quality alert, signed so it cannot be faked, switches the assistant to its checked offline answers until the alert clears.
- OpenAI, Azure and local AI models are chosen by a setting, and the whole interface restyles from shared design tokens (named colours and sizes kept in one place).
- Decisions are written down as decision records (short notes of what was decided and why), and every new failure becomes an eval before it is fixed.

Every customer, account and balance shown is fictional; the eval and test results are real, measured on 4 Nov 2026. Contact: byron@icode.net

Music: "Inspired" by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Narration: AI-generated voice (Kokoro-82M, voice bf_emma).
