---
name: skeleton
description: Build the walking skeleton - repo, one-command setup, formatter, linter, type checker, tests, CI, and the thinnest end-to-end path deployed to a real URL, before any features. Use after design is approved, or when a project has no CI, no tests, or nothing deployed.
---

# Skeleton: end to end, deployed, before features

**Output:** a repo where one command runs the app, one command runs the tests, CI runs on every push, and the thinnest path (one screen/command → one endpoint → one table → response) is live.

## Steps (show the person each command's real output)
1. **Repo layout** per `references/se-04-code-and-testing.md` ("Repo layout"): README, `.env.example`, `docs/adr/`, `src/` by business area, `tests/`, `migrations/`, `infra/`, CI folder. `.gitignore` includes `.env` and build output.
2. **Tooling:** formatter, linter, type checker, test runner, lockfile; a pre-commit secret scanner (gitleaks).
3. **One command to run, one to test** (a Makefile, `justfile`, or package scripts), written in the README.
4. **The thinnest path:** one UI screen or CLI command → one API endpoint → one database table with a migration → back. Crude is fine.
5. **Tests:** one unit test and one integration test (real database in a container) on that path.
6. **CI** (`se-04`, "The CI/CD pipeline"): install from lockfile → format/lint/types/secret scan → tests → build once. Branch protection on main if the host allows.
7. **Deploy** to a real URL on the size-default host (`se-05`); automate it from CI; prove rollback works once.
8. **Minimum operations** (`se-05`): error tracking, structured logs with a request id, an uptime check, automated backups.
9. **AI projects add:** the model gateway module (pinned model id from config, timeout, retries, cost cap, logging), one trace per request, and the eval script that runs the golden set and prints the numbers (`ai-03`, Blocks 11–12; `ai-05`).
10. Log it. Tell the person what's live, how to run it, and how to roll back.

## Rules
- Don't build features here. The skeleton's job is to make every later change cheap and safe.
- Never commit secrets; check with the scanner before the first push.
- Ask before creating cloud resources that cost money or before the first production deploy.

## References
`references/se-04-code-and-testing.md`, `references/se-05-delivery-and-operations.md`, `references/ai-03-ai-blocks.md`, `references/ai-05-evals-and-iteration.md`.
