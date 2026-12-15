# Lifecycle: design → develop → test → validate

The one path work travels in every workspace project. Each **stage** ends on a **gate**: a checkable condition, not a feeling. Passing a gate is what lets the next stage start. Skipping a stage is allowed only when the row below says so, and the skip is said out loud.

Skills own the *how* of each stage. This file owns the *order* and the *gates*.

## Stages

| # | Stage | Skill (type it / it fires) | Artifact | Gate: the stage is done when |
|---|---|---|---|---|
| 0 | **Frame** | `/kit` | none | The situation matches one flow, and the first skill is named. |
| 1 | **Design** | `/grill` (runs `grilling`, `domain-modeling`, `design-doc`) | `GLOSSARY.md`, `docs/adr/`, design-doc tags | The grilling frontier is empty, the user confirmed shared understanding, and every claim nobody can settle in talk is tagged `[MEASURE]` or `[OPEN]`. |
| 1a | Detour: **Spike** | `spike` | `prototypes/<name>/` + verdict | The spike's one question has a verdict (a number against a threshold, or a choice), written back into the design doc. |
| 1b | Detour: **Research** | `research-notes` | `docs/research/<slug>.md` | Every claim the decision waits on cites a primary source. |
| 2 | **Specify** | `/to-spec` | `.scratch/<feature>/spec.md` | Seams confirmed by the user, and every user story maps to a row in the spec's Verification Plan. |
| 3 | **Segment** | `/to-tickets` | `.scratch/<feature>/issues/NN-*.md` | The user approved the breakdown: every ticket has blocking edges, a seam, a verify command, an evidence level, and an `Owns` set. |
| 4 | **Develop** | `/implement` or `/implement-spec` (drive `tdd`) | code + tests | Every slice went red then green at its seam, and the project's check command is green. |
| 5 | **Review** | `two-axis-review` | review report | No hard Standards finding and no Spec "missing/wrong" finding is left unaddressed. |
| 6 | **Validate** | `verify-gate` | `## Evidence` table on the ticket | Every acceptance criterion has evidence at its required level, or is listed as UNVERIFIED with the reason. |
| 7 | **Learn** | `/retro` | changes to project env or to this kit | Each proposal is accepted (and applied) or rejected by the user. |

## Allowed shortcuts

| Situation | Skip | Never skip |
|---|---|---|
| Change fits one session and one context window | 2 and 3: `/implement` straight after `/grill`, same context | 4, 5, 6 |
| Pure bug fix | 1 to 3: start at `diagnose`, which carries its own gates | 6 (the original repro must go green) |
| Throwaway spike | 2 to 5 | The verdict write-back |
| Docs-only change | 4, 5 | 6 if the doc makes a checkable claim |

## Foggy efforts

When the destination is too big for one session (a version milestone, a design doc full of `[OPEN]`), stage 1 becomes `/wayfinder`. Each of its tickets resolves one decision. When its map clears, merge onto stage 2 at `/to-spec`.

## Upkeep

Not feature work: run `/deepen` every few days. It surveys hot spots for **deepening opportunities** (shallow modules to make deep); a picked candidate is grilled, then enters the main flow at stage 2 or 4. This is the standing defence against a ball of mud, because agents accelerate entropy as fast as they accelerate code.

## Cross-cutting rules

- **Honest status.** "Done" means gate 6 passed. Anything else is reported as what it is: written, not run; run, not verified; verified only at a lower level.
- **One source of truth per fact.** Decisions live in the design doc or an ADR; terms in `GLOSSARY.md`; work in `.scratch/`. Other files point, never copy.
- **Facts are the agent's job, decisions are the user's.** An agent looks things up itself; it never answers a design question on the user's behalf.
- **Context hygiene.** Keep stages 1 to 3 in one unbroken context. Decide continue, new session, handoff, subagent or compact only **at** a stage boundary (`delegate` skill, PHASE-BOUNDARIES.md).
- **Environment over effort.** A mistake an agent makes twice becomes a check (`guardrail` skill), not a longer CLAUDE.md.

## Where things live in a project

```
<project>/
├── CLAUDE.md                ← short; points at docs/agents/workflow.md
├── GLOSSARY.md              ← created lazily by domain-modeling
├── docs/
│   ├── agents/workflow.md   ← tracker, design doc, check/run commands (written by /kit-init)
│   ├── adr/                 ← created lazily
│   ├── research/            ← research-notes output
│   └── learning/            ← learn-feature records
├── prototypes/<name>/       ← spikes, each with a README holding question + verdict
└── .scratch/
    ├── <feature>/spec.md, issues/NN-slug.md
    ├── <effort>/map.md, issues/   ← wayfinder
    ├── bugs/<slug>.md             ← diagnose log (long hunts only)
    └── handoffs/YYYY-MM-DD-slug.md
```

A project without `docs/agents/workflow.md` uses these defaults: local `.scratch/` tracker, no design doc, check command unknown (ask once, then suggest `/kit-init`).
