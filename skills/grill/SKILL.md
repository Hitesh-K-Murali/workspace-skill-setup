---
name: grill
description: A relentless interview to sharpen a plan or design, writing the glossary, ADRs, and design-doc tags as decisions land.
disable-model-invocation: true
argument-hint: "The plan, feature, or decision to grill"
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/grill-with-docs
---

Read the project's `docs/agents/workflow.md` if it exists.

Call the Skill tool twice, for "grilling" and "domain-modeling".

If `workflow.md` names a living design doc, or the topic is covered by one, also call the Skill tool with "design-doc", so each resolved decision updates its tag and decision-log row in that doc during the session.

This is stage 1 of `C:/Users/hibub/workspace/_kit/protocols/lifecycle.md`. Its gate: the frontier is empty, the user confirmed shared understanding, and every claim no one can settle in conversation is tagged `[MEASURE]` (needs numbers) or `[OPEN]` (needs a decision or experiment). End by naming the next stage: `/to-spec` for a multi-session build, `/implement` in this context for a small one, or a `spike` detour.
