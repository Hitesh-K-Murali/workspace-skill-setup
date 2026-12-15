---
name: wait-what
description: Stop. That last message did not land, so re-pitch it plainly in the project's own vocabulary.
disable-model-invocation: true
metadata:
  upstream: mattpocock/skills@4ae2317 skills/productivity/wait-what
---

Wait, I don't understand where you've got to. Re-pitch your last message: give me the missing context first, in ASD-STE100 Simplified Technical English (short sentences, one idea each, active voice), using the terms from the project's glossary (`GLOSSARY.md`, or the glossary section `docs/agents/workflow.md` names). Shorter than before, not longer.

If you used a term the glossary doesn't have, say so: either it's jargon to drop, or a gap to add with the `domain-modeling` skill.
