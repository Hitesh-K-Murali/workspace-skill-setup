---
name: wayfinder
description: Plan a huge, foggy effort (more than one session can hold) as a shared map of decision tickets, and resolve them one per session until the way to the destination is clear.
disable-model-invocation: true
argument-hint: "A loose idea to chart, or a map path to work through"
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/wayfinder
---

A loose idea has arrived, too big for one session and wrapped in fog: the way from here to the **destination** isn't visible yet. This skill charts the way as a **map** of **decision tickets** (questions whose answer is a decision, not slices of a build), then works them one per session until the route is clear. It is the foggy-effort variant of stage 1 in `C:/Users/hibub/workspace/_kit/protocols/lifecycle.md`.

## Plan, don't do

Each ticket resolves a decision; the map is done when nothing is left to decide before someone builds. The pull to just do the work is the signal you've reached the edge of the map: hand off to `/to-spec`, which collapses the map's decisions into a buildable plan. An effort may override this in its map's **Notes**.

## Refer by name

In everything the user reads, refer to tickets by title, never by bare number. A wall of `03, 07, 11` is illegible; names read at a glance. The path rides inside the name: `[Pick the NAT traversal library](issues/03-nat-library.md)`.

## Where the map lives

Read `docs/agents/workflow.md`. On the local tracker (the default):

- **Map**: `.scratch/<effort>/map.md`.
- **Tickets**: `.scratch/<effort>/issues/NN-<slug>.md`, numbered from `01`.
- Each ticket's header: `Type:` (`research` | `spike` | `grilling` | `task`), `Status:` (`open` | `claimed by <name> <date>` | `resolved` | `out-of-scope`), `Blocked by: NN, NN` or `none`.
- **Frontier**: tickets that are `open`, whose blockers are all `resolved`, and unclaimed. Lowest number first.

### Map body

```markdown
# Map: <effort>

## Destination

<what reaching the end looks like: a spec, a locked decision, a migration. One or two lines.>

## Notes

<domain; skills every session should call; design doc path; standing preferences>

## Decisions so far

<!-- one line per resolved ticket: link + one-line gist. The ticket holds the detail. -->

## Not yet specified

<!-- fog: in-scope questions not yet sharp enough to ticket -->

## Out of scope

<!-- ruled beyond the destination; never graduates -->
```

### Ticket body

```markdown
# NN: <question as a title>

Type: grilling
Status: open
Blocked by: none

## Question

<the decision or investigation this ticket resolves, sized to one session>

## Answer

<!-- written on resolution -->
```

## Ticket types

- **research** (AFK): facts from docs, specs, or source. Resolved by a subagent that calls the Skill tool with "research-notes". Several may run in parallel.
- **spike** (HITL): a cheap concrete artifact to react to, or a measurement. Call the Skill tool with "spike". Links the spike folder.
- **grilling** (HITL, the default): conversation. Call the Skill tool twice, for "grilling" and "domain-modeling". The agent never answers its own questions on the user's behalf.
- **task** (AFK or HITL): manual work that must happen before a decision can be made (provision access, collect a device, move data to see its shape). Its answer records what was done and any facts later tickets need.

## Fog of war

The map is deliberately incomplete. **Ticket when** the question is already sharp, even if blocked. **Not yet specified when** you can't phrase it sharply yet; don't pre-slice fog into ticket-sized pieces. Resolving a ticket clears the fog ahead of it: graduate what is now specifiable into new tickets and remove it from **Not yet specified**.

Work past the destination is **out of scope**, not fog: set the ticket's status to `out-of-scope` and leave one line (gist plus why) in the map's **Out of scope** section.

## Invocation

Never resolve more than one ticket per session, except research tickets.

### Chart the map (given a loose idea)

1. **Name the destination.** Call the Skill tool twice, for "grilling" and "domain-modeling". The destination fixes the scope, so settle it first.
2. **Seed from the design doc.** If the project has a living design doc, read its `[OPEN]` and `[MEASURE]` items and its open-issues list (call the Skill tool with "design-doc"). Each one inside the destination is a candidate ticket or fog patch; `[MEASURE]` items become `spike` tickets with a threshold.
3. **Map the frontier.** Grill **breadth-first**: fan out across the whole space, surfacing open decisions and the first steps takeable now. If this surfaces no fog (the whole journey fits one session), you don't need a map: stop and ask the user how to proceed.
4. **Write the map and tickets.** Then wire `Blocked by` in a second pass, once every ticket has its number.
5. **Fire research subagents** for each `research` ticket, in parallel, each with a fresh context window and a `delegate` brief.
6. **Stop.** Charting is one session's work; it resolves nothing by hand.

### Work through the map (given a map path)

1. Load the map: the low-resolution view, not every ticket body.
2. Choose the ticket: the one the user named, else the first frontier ticket. **Claim it first.**
3. Resolve it as its `Type:` says. Zoom into related tickets only as needed. Call the skills the map's **Notes** name.
4. Record: write the `## Answer`, set `Status: resolved`, append a gist line to **Decisions so far**. If the answer settles a design-doc item, write it back there too (tag change and decision-log row).
5. Graduate fog into new tickets, rule anything past the destination out of scope, and update or close tickets the decision invalidated.

Expect other sessions to edit the map concurrently: re-read `map.md` immediately before writing to it.
