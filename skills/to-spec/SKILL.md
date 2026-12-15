---
name: to-spec
description: Turn the current conversation into a spec with seams and a verification plan, saved to the project tracker. No interview, just synthesis of what was already discussed.
disable-model-invocation: true
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/to-spec
---

Synthesise the conversation and your understanding of the codebase into a spec. Do NOT interview the user again: write down what is already known. This is stage 2 of `C:/Users/hibub/workspace/_kit/protocols/lifecycle.md`.

## Process

1. **Load the project's frame.** Read `docs/agents/workflow.md` (tracker, design doc, verification commands); if it is missing, use the lifecycle defaults. Explore the code you haven't seen yet. Use `GLOSSARY.md` vocabulary throughout and respect ADRs in the area.

2. **Check the design-doc footing.** If a living design doc covers this feature, list every claim the spec relies on with its tag. A spec builds on `[DECIDED]`. Anything it needs that is `[PROPOSED]` goes under *Decisions this spec assumes* for the user to confirm; anything `[OPEN]` or an unmeasured `[MEASURE]` blocks the spec, so stop and name the detour (`spike` or `/grill`) instead of writing around it.

3. **Sketch the seams** at which the feature will be tested. Prefer existing seams; use the highest seam possible; the ideal number is one. Check with the user that the seams match their expectations. This is the one question this skill asks.

4. **Write the spec** with the template below to `.scratch/<feature-slug>/spec.md` (or the tracker `workflow.md` names). Set `Status: ready`.

Done when the file exists, every user story maps to at least one Verification Plan row, and the user confirmed the seams.

<spec-template>

# <Feature name>

**Status:** ready
**Design doc:** <path §section, or none>

## Problem Statement

The problem the user faces, from the user's perspective.

## Solution

The solution, from the user's perspective.

## Decisions this spec assumes

`[PROPOSED]` items from the design doc this spec builds on, each with its section. Empty when everything is `[DECIDED]`.

## User Stories

A LONG, numbered list covering every aspect of the feature:

1. As a <actor>, I want <feature>, so that <benefit>

## Implementation Decisions

The modules built or modified and their interfaces, architectural decisions, schema and format changes, API and wire contracts, specific interactions. No file paths or code snippets: they go stale. Exception: a prototype snippet that encodes a decision more precisely than prose (state machine, reducer, schema, wire format) may be inlined, trimmed to the decision-rich part, noted as from a spike.

## Seams

Each agreed seam: what it is, what a test there catches, what it misses.

## Verification Plan

How we will know it works, before anyone builds it. One row per behaviour, using the evidence ladder from the `verify-gate` skill:

| User stories | Behaviour | Seam / method | Evidence level | Threshold or expected result |
|---|---|---|---|---|
| 1, 2 | <behaviour> | <seam, or the run command> | E2 / E3 / E4 / E5 | <literal expected result, or the number to beat> |

Default levels: E2 for logic, E3 for anything a user or another process touches at runtime, E4 for every `[MEASURE]`, E5 when only a real device or network can show it.

## Testing Decisions

What makes a good test here (external behaviour only), which modules get tested, prior art in the codebase.

## Out of Scope

What this spec deliberately does not cover.

## Further Notes

</spec-template>
