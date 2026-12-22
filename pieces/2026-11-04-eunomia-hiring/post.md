# Posts: Eunomia: how it is engineered

Drafts for the owner to edit and publish. Replace [link] with the video's address once it is uploaded.

## LinkedIn

Rules decide what happens. A model is a tool the loop may call, never the controller.

This is how Eunomia, iCode's savings concierge, is engineered. Every answer runs a fixed ten-step control loop, traced step by step in Langfuse through OpenTelemetry (an open standard for recording what software does). 802 tests run in under 20 seconds (measured 4 Nov 2026), and evals (automatic tests of the answers) gate every release that changes behaviour.

Every new failure becomes an eval before it is fixed.

Watch: [link]

Questions or a demo: byron@icode.net

#SoftwareEngineering #AIEngineering #Evals

Music: "Inspired" by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Narration: AI-generated voice (Kokoro-82M, voice bf_emma).

## YouTube

Eunomia: how it is engineered

The engineering cut: the deterministic ten-step control loop, the developer view, OpenTelemetry traces in Langfuse, 802 tests in under 20 seconds and the continuous-integration stages, the eval release gate, signed alerts, one call path for OpenAI, Azure and local models, design tokens, and written decision records. Test figures were measured on 4 Nov 2026 on a clean checkout.

Every customer and figure shown is fictional. Contact: byron@icode.net

Music: "Inspired" by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Narration: AI-generated voice (Kokoro-82M, voice bf_emma).
