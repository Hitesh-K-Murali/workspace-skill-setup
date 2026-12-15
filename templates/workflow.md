# Agent workflow: <project name>

Read by every kit skill before it touches this project. Edit by hand any time; re-run `/kit-init` only to start over.

## Issue tracker

<!-- one of: local | github | other -->
**Tracker:** local

- Feature work: `.scratch/<feature-slug>/spec.md` and `.scratch/<feature-slug>/issues/NN-<slug>.md` (one file per ticket, numbered from 01 in dependency order).
- Status line near the top of each ticket: `ready` | `claimed by <agent> <YYYY-MM-DD>` | `done` | `blocked: <why>`.
- Conversation on a ticket appends under `## Comments`; a worker's report appends under `## Report`; validation under `## Evidence`.
- Wayfinding maps: `.scratch/<effort>/map.md` with child tickets in `.scratch/<effort>/issues/`.

## Design doc

<!-- path to the living design doc, or "none" -->
**Living design doc:** none

Uses the workspace status tags (`[DECIDED] [PROPOSED] [OPEN] [STRUCK] [MEASURE] [PARKED]`). See the `design-doc` skill.

## Domain docs

**Glossary:** `GLOSSARY.md` <!-- or the design doc's glossary section, e.g. `design.md §6` -->
**ADRs:** `docs/adr/` (created lazily)

- Read the glossary before exploring code or naming anything: issue titles, test names, hypotheses, identifiers.
- Use its terms exactly; never its _Avoid_ synonyms. A concept with no term yet is a signal: you are inventing language (reconsider), or there is a real gap (raise it via `domain-modeling`).
- Output that contradicts an ADR or a `[DECIDED]` item says so: "Contradicts ADR-0007, worth reopening because…".

## Verification

| What | Command | Notes |
|---|---|---|
| **Check** (fast: lint + types + unit) | `<command>` | Must finish in under ~60 s and exit non-zero on failure. |
| **Full tests** | `<command>` | Run once at the end of a ticket. |
| **Run / see it work** | `<command or .claude/launch.json name>` | What `verify-gate` uses for E3 evidence. |

## Commits

**Agent commits:** ask <!-- one of: per-ticket | ask | never -->

## Project notes

<!-- unwritten conventions, gotchas, things no config file says -->
