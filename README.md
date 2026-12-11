# Jasper Nathaniel · Engineering skills

One repo, one folder per skill. Every skill follows the same [build playbook](PLAYBOOK.md): idea → problem → frame → measure → skeleton → slices → validate → ship → learn, with checks at every gate.

## Skills

| # | Skill | What's in it | Start with |
| --- | --- | --- | --- |
| 1 | [AI engineering](skills/ai-engineering/README.md) | Engineering Manual, SOPs, Builder's Manual, Builder Kit, Learning Map, and the Filing Analyst build with its full evidence trail | [AI checks per gate](skills/ai-engineering/checks.md) |

## Add a skill

1. Copy `skills/_template/` to `skills/<skill-name>/`.
2. Fill in its `README.md` and `checks.md` (what the skill adds at each playbook gate).
3. Keep all of the skill's code, docs and records inside its folder.
4. Add a row to the table above. If the skill has checks that run in CI, add a job for it in `.github/workflows/policy.yml`.

## Layout

| Path | Holds |
| --- | --- |
| `PLAYBOOK.md` | The shared path from idea to shipped, with gates and checks |
| `skills/<skill>/` | Everything for one skill |
| `skills/_template/` | Starting point for a new skill |
| `unsorted/` | Material from the old Faultline Labs firm repo that isn't a skill yet; waiting on a keep-or-remove decision |
