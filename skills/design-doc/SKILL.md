---
name: design-doc
description: Conventions for living design docs (status tags, append-only decision log, [MEASURE] to spike). Use when reading or editing a design doc, or writing a decision back into one.
---

# Design doc

A **living design doc** is the project's single source of truth for *what we believe and how sure we are*. Its leading device is the **status tag**: every claim-bearing section carries one, so a reader knows at a glance what is settled.

## Status tags

| Tag | Meaning | Who may set it |
|---|---|---|
| `[DECIDED]` | The owner committed. Change only with new information. | The owner only |
| `[PROPOSED]` | Recommended in discussion or review, not yet committed. | Anyone |
| `[OPEN]` | Unresolved. Needs a decision, an experiment, or both. | Anyone |
| `[STRUCK]` | Considered and rejected. Kept so nobody re-proposes it blindly. | The owner only |
| `[MEASURE]` | A claim that needs real numbers before anything relies on it. | Anyone |
| `[PARKED]` | Agreed direction for a later version. Out of scope until then, except for the seams it needs now. | The owner only |

An agent proposes; the owner decides. An agent never writes `[DECIDED]`, `[STRUCK]` or `[PARKED]` on its own judgement: it writes `[PROPOSED]` and asks.

## Reading a large doc

Design docs grow past what is worth loading whole. Read the header and table of contents, then grep for the section and tags you need (`\[(OPEN|MEASURE)\]` for what is unsettled, `\[STRUCK\]` before proposing anything). Cite sections by number (`§9.6`).

Before proposing an idea, grep `[STRUCK]` in its area. If the idea was struck, say so and give the struck reason; reopen it only with new information, flagged as "Reopens [STRUCK] §x because…". Treat a contradiction with `[DECIDED]` the same way: surface it, never overwrite it silently.

## Writing back

When a conversation resolves something the doc covers, write it back **in the same turn**, not later:

1. Edit the section in place and change its tag.
2. Append a row to the decision log. The log is **append-only and dated**: supersede an old row with a new one, never rewrite it.

   ```
   | YYYY-MM-DD | <decision, one line> | <old tag> → <new tag> | <why, one line> | <pointer: ADR, ticket, spike, or §> |
   ```

3. If the change closes an item in an open-issues list, mark it resolved with a pointer rather than deleting it.

If the doc has no decision log yet, propose adding one as the last section before writing the first row.

## `[MEASURE]` and `[OPEN]` items are work

Each `[MEASURE]` claim needs a **threshold** ("p95 upload of a 5 MB photo over LTE under 8 s") and a spike to measure it (call the Skill tool with "spike", measure branch). Nothing downstream relies on the claim until the spike's verdict is written back. A `[MEASURE]` with no stated threshold is an `[OPEN]` question in disguise: ask for the threshold first.

A doc whose `[OPEN]` items are too many for one session to resolve is a wayfinding job: tell the user to run `/wayfinder` seeded from the doc's open-issues list.

## Drafts

Keep **one** living file. When a new draft is genuinely needed (a major restructure for review), the new file names its predecessor in its header and the old file gets one line at the top pointing forward. Never leave two files that both claim to be current.
