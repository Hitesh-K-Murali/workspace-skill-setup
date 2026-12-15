---
name: delegate
description: Protocol for briefing, claiming, and reporting between agents, and for splitting work at phase boundaries. Use when dispatching or coordinating any subagent or session.
---

# Delegate

Agents in this workspace talk through **briefs** going out and **reports** coming back, and they coordinate through **context pointers** (paths to the spec, ticket, notes, commits), never by pasting what a pointer already reaches. Communication is sparse: a worker that needs your whole conversation was given the wrong task.

## Roles

| Role | Does | Never |
|---|---|---|
| **Lead** | Talks to the user, owns decisions, routes work, merges results | Hands a user decision to a worker |
| **Worker** | Builds one ticket or task inside its `Owns` set | Edits outside `Owns` without noting it first; answers a design question itself |
| **Explorer** | Reads and writes notes; finds facts | Edits project files |
| **Reviewer** | Reads a diff or files against standards or a spec | Edits files; sees the implementer's reasoning (fresh eyes are the point) |

Every worker, explorer and reviewer starts with a **fresh context window**. In Claude Code that is the Agent tool with a non-fork subagent type (`general-purpose`, or `Explore` for read-only), in the background where you can keep working meanwhile; add `isolation: "worktree"` for a worker in a git repo.

## The brief

Every dispatch carries this, filled in, and nothing that a pointer already covers:

```
# Brief: <short title>
Role: worker | explorer | reviewer
Goal: <one sentence>
Done when: <a checkable criterion, ideally a command that goes green>
Context pointers: <paths: spec, ticket, GLOSSARY.md, ADRs, notes, design-doc §>
Owns: <paths it may edit; "none" for explorer and reviewer>
Verify with: <command, and the evidence level it must reach>
Guardrails: <hard limits only: no pushes, no edits outside Owns, no real user data>
Decisions: you make none. Record any you hit under "Decisions needed" and keep going on what they don't block.
Report: in the report format below, under 300 words, to <the reply | ticket ## Report | file path>
```

**Done when** is the field that matters most: a vague bound ("understand the module") invites the worker to stop early. Make it observable.

## The report

Every worker, explorer and reviewer answers in this shape:

```
Status: done | partial | blocked
Evidence: <command → result, with level, e.g. "python -m unittest tests.test_store → 6 passed (E2)">
Changed: <paths>, or none
Pointers: <notes or files written for others to read>
Decisions needed: <questions only the user can answer>, or none
Surprises: <anything the lead's picture is probably wrong about>, or none
```

As lead, read the report and the evidence, not the worker's transcript. A report without evidence is `partial` whatever its status line says; ask for the evidence or run it yourself.

## Channels

| When | Channel |
|---|---|
| The lead waits for the answer | The subagent's reply (Agent tool result) |
| Work outlives the lead's turn, or several agents share a feature | The ticket file: claim in `Status:`, discussion under `## Comments`, results under `## Report` and `## Evidence` |
| A new session, harness, person, or directory takes over | A handoff file (see [HANDOFF-FORMAT.md](HANDOFF-FORMAT.md)) |
| A fact several agents need | One notes file under `.scratch/<feature>/notes/`, pointed at, never copied |

## Claims and concurrency

- **Claim before work.** Set the ticket's `Status: claimed by <agent-name> <YYYY-MM-DD>` and save it first. An unclaimed `ready` ticket whose blockers are `done` is on the frontier; a claimed one is not.
- **Disjoint `Owns`.** Two agents run at the same time only when their `Owns` sets don't overlap. Overlap means sequence them, or use separate worktrees and merge.
- **One writer per file.** A shared file (schema, wire format, config) has exactly one owning ticket at a time.
- **Comments are append-only** and dated: `- YYYY-MM-DD <agent-name>: <message>`.

## When to split

Decide at a **phase boundary**, never mid-phase: continue, start fresh, hand off, dispatch a subagent, or compact. Read [PHASE-BOUNDARIES.md](PHASE-BOUNDARIES.md) for the ordered questions. In the Claude desktop app, "start fresh" is a new session and "hand off to a parallel task" can be a new session seeded with a handoff file.
