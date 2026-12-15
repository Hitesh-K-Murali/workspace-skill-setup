---
name: to-tickets
description: Break a spec, plan, or the current conversation into tracer-bullet tickets, each with blocking edges, a seam, a verify command, an evidence level, and an Owns set for safe parallel work.
disable-model-invocation: true
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/to-tickets
---

# To tickets

Break the work into **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it and the files it **owns**. This is stage 3, **segmentation**, of `C:/Users/hibub/workspace/_kit/protocols/lifecycle.md`.

## 1. Gather context

Work from the conversation. If the user passed a spec path, read the whole file. Read `docs/agents/workflow.md` for the tracker. Use `GLOSSARY.md` vocabulary, and respect ADRs and design-doc tags in the area.

## 2. Explore for prefactoring

Look for changes that make the work easier first: "make the change easy, then make the easy change". A prefactor is its own ticket at the front of the graph.

## 3. Draft the slices

<vertical-slice-rules>

- Each slice cuts a narrow but COMPLETE path through every layer it needs (storage, protocol, API, UI, tests): vertical, never one horizontal layer.
- A completed slice is demoable or verifiable on its own.
- Each slice fits one fresh context window.
- Prefactoring comes first.

</vertical-slice-rules>

Give every ticket these fields:

- **Blocked by**: the tickets that must finish first, or none.
- **Seam**: where its tests live (from the spec's Seams).
- **Verify**: the command that proves it, and the **evidence level** it must reach (the spec's Verification Plan rows it covers).
- **Owns**: the modules or path globs it expects to edit. This is what makes parallel work safe.
- **Mode**: `AFK` (an agent can finish it alone) or `HITL` (needs the human: a device, a credential, a judgement).

**Segmentation rule.** Two tickets that could sit on the frontier at the same time must have disjoint `Owns` sets. Where they overlap, either add a blocking edge so they run in sequence, or merge them. Shared files (a schema, a wire format, a config) are owned by exactly one ticket, usually an early one that the others are blocked by.

**Wide refactors** are the exception to vertical slicing: sequence them as **expand, migrate, contract**. Expand adds the new form beside the old; migrate tickets move call sites in batches sized by blast radius, each blocked by the expand; contract deletes the old form, blocked by every migrate batch.

## 4. Quiz the user

Present the breakdown as a numbered list: title, blocked by, owns, mode, and what it delivers. Ask:

- Does the granularity feel right (too coarse, too fine)?
- Are the blocking edges right: does each ticket depend only on what genuinely gates it?
- Do any `Owns` sets collide on the same frontier?

Iterate until the user approves.

## 5. Publish

**Local tracker** (the default): one file per ticket at `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01` in dependency order. Never one combined file. **Other trackers**: follow `workflow.md`; use native blocking links where the tracker has them.

Do not modify the spec, except to add a `## Tickets` list of pointers at its end.

Done when every approved ticket exists as its own file with every field filled.

<local-ticket-template>

# <NN>: <Ticket title>

**Status:** ready
**Blocked by:** <NN, NN> or none (can start immediately)
**Mode:** AFK | HITL
**Spec:** <path to spec.md>
**Seam:** <seam>
**Owns:** <modules or path globs>
**Verify:** `<command>` at E<level>

## What to build

The end-to-end behaviour this ticket makes work, from the user's perspective, not a layer-by-layer list.

## Acceptance criteria

- [ ] <criterion with a literal expected result>
- [ ] <criterion>

## Comments

## Report

## Evidence

</local-ticket-template>

Avoid file paths in prose and code snippets (they go stale); `Owns` is the one place paths belong, because it is a coordination fact, not a description. Exception: a spike snippet that encodes a decision more precisely than prose, trimmed and noted.
