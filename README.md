# Faultline Labs

The company repo. It holds the firm's governing documents now, and the code, records and registries as the work starts.

## Governing documents

| Document | Its job | Start with |
| --- | --- | --- |
| [Standard Operating Procedures](handbook/sop.md) | How the work is done, step by step | **Start here** (top of the file) |
| [The AI Engineering Manual](handbook/engineering-manual.md) | What must be true technically, and why. Wins any conflict | The engineering laws and the glossary |
| [Company Build Map](handbook/build-map.md) | Training: every course lesson mapped to what it becomes here | How to read the tables |

The live, editable versions are Claude docs. These files are snapshots exported from them; when a document changes, export it again and commit it here through OPS-09 (change an SOP).

## Run the firm with Claude Code

Open this repo in Claude Code. `CLAUDE.md` makes every session follow the handbook: no work order means no code, the five rules hold, and decisions stay with the accountable person.

| Command | SOP | Use it to |
| --- | --- | --- |
| `/intake <what arrived>` | OPS-02 | Log an idea, request or bug |
| `/work-order <intake row>` | OPS-04 | Draft a lean (or `full`) work order from evidence |
| `/golden-set <WO-id>` | ENG-9.2 | Build the golden set and lock its test part |
| `/task <WO-id> <task>` | OPS-07 | Build one task inside its scope, through the verification gate |
| `/weekly-review` | OPS-10 | Prepare Friday's review pack |
| `/proposal <account> <product\|pilot>` | OPS-14/11/15 | Draft a proposal or a client pilot pack |

**Day one:** fill every blank in `decisions/DEC-001.md` (the charter), then run `/intake` for the first item.

## Policy checks

`python scripts/check_policy.py` runs on every push (`.github/workflows/policy.yml`). It fails on: incomplete component cards, work orders without one Type and one Flow, work orders past framing without a `-frozen` tag, "latest" model aliases, a locked test set that changed since `test.lock` was written, and likely secrets.

## Layout

| Folder | Holds |
| --- | --- |
| `intake/register.csv` | Every new item, append-only (OPS-02) |
| `discovery/` | Interview notes and real examples (OPS-03) |
| `work/` | Work orders `WO-YYYY-NNN.md` |
| `components/` | Component cards `CMP-NNN.md` |
| `knowledge/` | Facts, rules and corpus |
| `evals/` | Golden sets, scorers and judges |
| `experiments/`, `evidence/` | Append-only registries |
| `decisions/`, `incidents/` | `DEC-NNN.md`, `INC-NNN.md` |
| `runs/` | Evidence for every SOP run, indexed in `runs/index.csv` |
| `sales/pipeline.csv`, `accounts/` | Pipeline (OPS-14) and customer health (OPS-17) |
| `finance/` | Prices, monthly numbers (OPS-15, OPS-16) |
| `clients/` | One folder per client, copied from `templates/client/` |
| `products/` | Gremlin and later product lines |
| `templates/` | Work orders, cards, decisions, incidents, client pack |
