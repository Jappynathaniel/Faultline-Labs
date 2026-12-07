---
name: secure
description: Threat-model and security-check a system or change - STRIDE on the data flows, the OWASP Top 10 and LLM Top 10 defaults, secrets, dependencies, privacy and the security level for the project's size. Use for new systems, before launch, for changes touching auth, money, personal data, uploads, external input or AI tools, or when asked "is this secure".
---

# Secure: threat model + defaults check

**Output:** a short threat model (in `docs/build/LOG.md` or `docs/security/threat-model.md`) and a list of gaps with fixes, ranked.

## Steps
1. **Draw the data flow** in text: users, components, stores, external systems, and the trust boundaries between them.
2. **STRIDE each flow** (`references/se-06-security-and-privacy.md`, "Threat modelling"): spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege. Focus first where money moves, personal data is stored, permissions are decided, or external input is parsed.
3. **Check the defaults table** in `se-06` ("The defaults that stop most attacks") against the code: access control per object, input validation, parameterised queries, auth library and Argon2id, sessions, secrets, headers, dependencies, uploads, SSRF, rate limits, errors, logging, admin tools.
4. **AI features:** also check the OWASP LLM Top 10 defaults in `references/ai-06-data-ops-security.md` and the guardrails block in `ai-08`/`ai-03`: retrieved text and tool results treated as data, write tools approved, output never passed to eval/SQL/shell, spend caps.
5. **Supply chain:** lockfiles, dependency alerts, secret scanning, pinned CI actions.
6. **Privacy:** what personal data, where every copy lives, retention, which laws apply (`se-06`, "Privacy").
7. **Compare with the size dial** in `se-06`: list what this size requires that's missing.
8. **Report** gaps ranked by risk, each with a concrete fix. Ask the person which to do now; add the rest to `PLAN.md`.

## Rules
- Never print, log or commit secrets you find; report their location and recommend rotation.
- Don't run attack tools against systems the person doesn't own or hasn't authorised.

## References
`references/se-06-security-and-privacy.md`, `references/ai-06-data-ops-security.md`, `references/ai-03-ai-blocks.md`, `references/ai-08-reference-architecture.md`.
