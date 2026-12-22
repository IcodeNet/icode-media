# Script: Eunomia: how it is engineered (for hiring managers)

Narration voice: Kokoro `bf_emma` (British English, AI-generated). Each heading is one scene, in order; the text under it is what the voice says.

## 1. Open

This is Eunomia, a savings concierge for UK platforms. And this is how it is engineered.

## 2. Loop

Every answer runs a deterministic control loop. Ten checked steps, from screening the input to serving the reply. Rules decide what happens; a model is a tool the loop may call, never the controller.

## 3. Ui

The developer view shows every turn as it ran. Pick a question, and its turn opens: the policy decision, the tool, each step's timing, and whether a model was called at all.

## 4. Trace

The same steps land in Langfuse through OpenTelemetry, with each tool's input and output, the policy decision, and the data and prompt versions behind the answer.

## 5. Tests

Eight hundred and two tests run in under twenty seconds. Golden turns pin the replies, and continuous integration adds browser tests, a black-box suite that only speaks HTTP, and container builds.

## 6. Evals

Behaviour is gated by evals. Local models are scored for grounded answers, and any wrong figure blocks the release. In its latest run, the gate caught eighteen. Withhold the evidence, and it blocks every model. Integration runs the gate whenever a change touches behaviour.

## 7. Alert

In production, a signed alert from Langfuse pauses every live model, and the checked offline path takes over until it eases.

## 8. Plug

OpenAI, Azure and local models share one call path, chosen by configuration. And the whole interface restyles from shared design tokens, held to a contract by tests.

## 9. Docs

Decisions are written down: decision records, best-practice notes and an evals playbook. And every new failure becomes an eval before it is fixed.

## 10. Close

Eunomia. Engineered so that every answer can be checked.
