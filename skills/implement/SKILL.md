---
name: implement
description: Implement one ticket, or a small agreed change, end to end: claim, build test-first at the agreed seam, review, validate with evidence, report.
disable-model-invocation: true
argument-hint: "Ticket path, or nothing to build what this conversation agreed"
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/implement
---

Implement the work in the ticket or the agreed conversation. This runs stages 4 to 6 of `C:/Users/hibub/workspace/_kit/protocols/lifecycle.md` for one ticket.

1. **Load.** Read `docs/agents/workflow.md` for the check, test and run commands and the commit policy. If the user passed a ticket, read it and say its title. If the reference is ambiguous, ask. Read its context pointers: the spec, `GLOSSARY.md`, ADRs and design-doc tags in the area.

2. **Claim.** If it is a ticket file whose blockers are all `done`, set `Status: claimed by <your session name> <YYYY-MM-DD>` and save **before** any other work. If a blocker is not done, or someone else holds the claim, stop and say so.

3. **Build.** Call the Skill tool with "tdd" and build at the ticket's **Seam**. The seam named in the ticket or spec is the agreement; don't re-ask for it. Stay inside the ticket's **Owns** set; if the work needs a file outside it, note that under `## Comments` before touching it, because another agent may own that file.

4. **Check often.** Run the check command after each green, single test files as you go, and the full suite once at the end.

5. **Review.** Call the Skill tool with "two-axis-review" against the ticket and spec. Fix every hard Standards finding and every Spec "missing" or "wrong" finding; list the judgement calls you chose not to act on.

6. **Validate.** Call the Skill tool with "verify-gate". It writes the ticket's `## Evidence` table.

7. **Commit** according to `workflow.md`: `per-ticket` commits to the current branch; `ask` asks first; `never` or no git repo skips it. The message says what changed and why, and carries one line `Door: one-way|two-way, blast radius: <word>`.

8. **Report.** Append a report to the ticket's `## Report` in the `delegate` report format (status, evidence summary, changed paths, decisions needed, surprises), then set `Status: done`, or `blocked: <why>` if the gate failed.

Done when the ticket's status is `done` with an Evidence table that passes `verify-gate`, or `blocked` with the reason stated. "Code written" is not done.
