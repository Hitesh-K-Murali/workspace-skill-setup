---
name: research-notes
description: Background research against primary sources, saved as a cited, dated note. Use when facts from docs, specs, or source code are needed before a decision.
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/research
---

Dispatch a **background agent** to do the research, so you keep working while it reads. Start it with a fresh context window and a brief in the `delegate` format (call the Skill tool with "delegate"). The brief carries the question, the decision it feeds, and the output path.

Its job:

1. Investigate against **primary sources**: official docs, specs and RFCs, source code at a pinned version, first-party APIs, release notes. Follow every claim back to the source that owns it; a blog post is a lead, not a citation.
2. Write the findings to one file, `docs/research/<slug>.md` (or the project's existing notes folder), with this shape:
   - **Question** and the decision it feeds.
   - **Answer**, in three lines or fewer.
   - **Findings**, each claim with its citation (URL plus version, commit, or date accessed).
   - **As of**: the date, because facts about tools and libraries go stale.
   - **Unknowns**: what the sources did not settle, worded as questions.
3. Report back with the path and the three-line answer.

Done when every claim in the file carries a citation and the lead session has the path. Research feeds the thinking; take the file into `/grill` or the decision it was for.
