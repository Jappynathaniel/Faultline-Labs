<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 8 · Planning, teams and product: building the right thing, together

*Most failed software isn't badly written; it's the wrong thing, built too slowly, by a team pulling in different directions. This part covers finding what to build, planning and estimating, working as a team (or alone), and launching.*

**Prince's note.** Fred Brooks observed in 1975 that *adding people to a late software project makes it later* (Brooks's law, *The Mythical Man-Month*): new people need training and every extra person adds communication paths. Basecamp's *Shape Up* answers the planning half: **fix the time, vary the scope.** Decide how much a problem is worth (the "appetite"), shape a solution to fit it, and cut scope rather than extending the deadline.

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Discovery** | Finding out what users need before building | Cheapest way to avoid building the wrong thing |
| **Product–market fit** | Enough people want it badly enough to keep using or paying | Before it, speed of learning matters most |
| **Backlog** | The ordered list of possible work | Order by value and risk, not by who asked loudest |
| **Shaping** | Defining a piece of work's problem, rough solution, boundaries and risks before committing a team | Fewer surprises mid-build |
| **Appetite** | How much time a problem is worth | Sets scope, not the other way round |
| **Estimate** | A forecast of effort, with uncertainty | A range, not a promise |
| **Cycle / sprint** | A fixed period of work (1–6 weeks) | A rhythm for planning and review |
| **Retrospective** | A regular team look at what to keep, stop and start | Continuous improvement of the process |
| **Design doc / RFC** | A written proposal reviewed before building | Cheap way to catch big mistakes |
| **Cohort** | Users grouped by when they started | Shows whether retention is improving |
| **North-star metric** | The one number that best captures the value users get | Aligns everyone |
| **Bus factor** | How many people could leave before the project is stuck | Raise it with docs and pairing |

---

## Find what to build
1. **Talk to users about their past behaviour, not your idea.** "Tell me about the last time you…" Ask what they did, what it cost, what they tried. Avoid "would you use…?": people are polite *(Rob Fitzpatrick, The Mom Test)*.
2. **Watch them work.** The workaround is the opportunity.
3. **Test the riskiest assumption cheaply first:** a landing page, a clickable prototype, doing the service manually ("concierge"), before code.
4. **Write the frame** (Part 1, Step 1) and the one outcome number.

## Plan in small, valuable slices
- Slice work **vertically**: each slice is a thin piece of user value through every layer (UI → API → DB), not "build all the database tables first".
- **Order the backlog by value and risk:** the riskiest unknowns early, the highest value next, nice-to-haves last.
- **Shape before you build** *(Shape Up)*: the problem, the appetite, the rough solution (sketches, not specs), the rabbit holes to avoid, and what's out of scope.
- **Cycles:** pick a fixed rhythm (1–2 weeks for small teams; Shape Up uses 6-week cycles plus a 2-week cool-down). At the end: demo working software, review the numbers, re-plan.

## Estimating
- Estimate **ranges with confidence**, not single numbers: "3–6 days, 80% sure".
- Break work down until each piece is a day or two; unknowns get a **time-boxed spike** (a short investigation) first.
- Track how long things actually took vs the estimate; use your real history to forecast.
- Add buffer for integration, review, testing and deployment; they're where estimates go wrong.
- When a deadline is fixed, **cut scope** early and openly; don't cut testing.

## Working solo vs in a team
| | Solo | Small team (2–8) | Several teams |
|---|---|---|---|
| Planning | A weekly list of priorities | Shared board, weekly planning, short daily check-in | Quarterly goals per team, dependencies managed explicitly |
| Review | Self-review next day + automated/AI review | Every change reviewed by a teammate | Code owners per area |
| Decisions | ADRs for future-you | ADRs + design docs for big work | RFC process, architecture review |
| Knowledge | README, runbooks | + pairing, rotating who works on what | + platform/internal docs, onboarding paths |
| Structure | — | One team owns the whole product | Teams own business areas end to end; architecture follows (Conway's law) |

**Team habits that compound:**
- Written decisions over meeting memory.
- Blameless culture: incidents and mistakes are learning, not blame *(Google SRE book)*.
- Psychological safety: Google's Project Aristotle found it was the strongest predictor of team effectiveness *(re:Work, 2015)*.
- Raise the bus factor: no part of the system only one person understands.

## Measuring the product
- **One north-star metric** + a few guardrails. Example for a scheduling app: "appointments completed per week", guarded by cancellation rate and support tickets.
- **Activation:** share of new users who reach the core value. Usually the biggest early lever.
- **Retention by cohort:** do people come back in week 1, 4, 12? Flat retention curves above zero mean you've found something.
- **Instrument key events** from launch (sign-up, core action, upgrade), with privacy in mind (Part 6).
- **A/B test** changes that matter when you have enough traffic; otherwise, talk to users and watch the cohorts.

## Launching
**Pre-launch checklist:**
- [ ] Core journeys tested end to end; load tested at 2× expected peak (Part 5)
- [ ] Error tracking, uptime checks, alerts and an on-call owner
- [ ] Backups automated and a restore tested
- [ ] Rollback tested; risky features behind flags
- [ ] Security basics (Part 6 size dial for your size); secrets rotated from development
- [ ] Privacy policy, terms, cookie consent where required; accessibility check
- [ ] Support channel and a way to tell users about incidents (status page)
- [ ] Analytics on the key events
- [ ] Rate limits and spend caps on anything costly

**Launch gradually:** internal users → a beta group → everyone. Watch errors and the key numbers at each step.

## Maintaining and retiring
- Budget ongoing time for maintenance: updates, security patches, small fixes. Software that nobody maintains decays.
- Keep a short list of what's deprecated and when it goes.
- **Retiring a system:** announce, migrate users and data, keep exports, turn off in stages, delete data per retention rules, and remove the infrastructure (and its costs).

## Costly mistakes
1. Building before talking to users.
2. Horizontal slices (all the backend, then all the frontend) with nothing usable for months.
3. Single-number estimates treated as promises.
4. Adding people to rescue a late project.
5. Measuring activity (features shipped) instead of outcomes (users helped).
6. A big-bang launch to everyone at once.
7. No time budgeted for maintenance.

Sources: Brooks, *The Mythical Man-Month* (1975); Singer, *Shape Up* (Basecamp, 2019); Fitzpatrick, *The Mom Test* (2013); Google re:Work, "Project Aristotle" (2015); Google SRE book on postmortem culture; Cagan, *Inspired*; Conway, "How Do Committees Invent?" (1968).
