---
name: handoff
description: Compact the current conversation into a handoff file so another session, harness, or person can continue the work.
disable-model-invocation: true
argument-hint: "What will the next session be used for?"
metadata:
  upstream: mattpocock/skills@4ae2317 skills/productivity/handoff
---

Call the Skill tool with "delegate", then write a handoff in its HANDOFF-FORMAT.md format and save it where that format says.

If the user passed arguments, they describe what the next session will focus on: tailor State, Open and Next step to that, and leave out what it won't need.

Reference existing artifacts (specs, tickets, ADRs, design-doc sections, commits) by path instead of restating them. Redact secrets and personal data.

Done when the file exists and the user has its full path, plus a one-line prompt they can paste to seed the next session ("Read <path> and continue from Next step").
