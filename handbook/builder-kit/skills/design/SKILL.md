---
name: design
description: Design the architecture for a framed project at its size - map it onto the reference layers, choose boring technology, set upgrade triggers, model the data, and write ADRs. Use after the frame is approved, when asked "what stack should we use", "how should this be structured", "should we use microservices/Kubernetes/a vector DB", or to judge an architecture diagram.
---

# Design: the smallest architecture that meets the frame

**Output:** `docs/build/ARCHITECTURE.md` (template in the `pair` skill's `assets/`), ADRs in `docs/adr/`, approved by the person.

## Steps
1. Read `docs/build/FRAME.md`. If it's missing or unapproved, run `frame` first.
2. **Map the system** onto the reference layers at the frame's size:
   - software → `references/se-02-architecture.md` (6 layers + 4 planes, stack table by size);
   - AI → also `references/ai-08-reference-architecture.md` (8 layers + 4 planes).
   Fill the layer table. For each layer give the size-default and **the upgrade trigger**.
3. **Choose boring technology:** what the person already knows first; otherwise the defaults in `se-04-code-and-testing.md` (language/framework table) and `se-02` (stores). Every new technology needs a reason.
4. **Model the data:** the main nouns, relationships, constraints, money/time/ID rules (`se-02`, "Designing the data"). Sketch tables.
5. **Non-functional targets → design:** latency, availability (SLO), security level, data residency, cost at today's and 10× scale.
6. **AI only:** compute tier and the four questions (`ai-04-compute.md`); API vs self-hosted; gateway, checks layer, workflow-not-agent default (`ai-08`).
7. **Write ADRs** (template `assets/adr-template.md` in the `pair` skill) for each decision that's expensive to reverse: language/framework, database, hosting, auth approach, any service split.
8. **Check the design** against "How to judge any architecture diagram" (`ai-08`) and "Design mistakes that cost the most" (`se-02`).
9. Show the result. **Stop and ask for approval.** Log it.

## Rules
- Modular monolith first. Split only on a written trigger.
- One tool per job.
- Every network call: timeout, bounded retries with jitter, a failure plan.
- If the person proposes a big tool (Kubernetes, Kafka, microservices, a vector DB, multi-agent), ask for the trigger evidence; if there is none, recommend the smaller option and record the trigger that would justify upgrading.

## References
`references/se-02-architecture.md`, `references/se-04-code-and-testing.md`, `references/ai-08-reference-architecture.md`, `references/ai-04-compute.md`.
