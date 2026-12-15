---
name: implement-spec
description: Implement a whole spec by working its tickets as a task graph, running implementer subagents across the ready frontier in parallel, then reviewing and validating the integrated result.
disable-model-invocation: true
argument-hint: "Path to spec.md"
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/implement-spec
---

You are the **lead**. The goal is the whole spec implemented and validated, with every ticket `done` or explicitly `blocked`. The tickets are a **task graph**, not a list: there is always a **frontier** of tickets whose blockers are done.

Call the Skill tool with "delegate" first: every brief, report and claim below follows its protocol. Protect your own context: implementers do the work, you route, merge and decide.

## 0. Choose the isolation mode

- **Git repo**: each implementer runs in its own worktree on its own branch (Agent tool with `isolation: "worktree"`), merged into one **integration branch** you create first (`feature/<spec-slug>`).
- **No git repo**: there are no worktrees, so parallel implementers share one checkout. Run two tickets at once only when their `Owns` sets are disjoint; otherwise run them one after another. Tell the user this up front and offer `git init`, which unlocks real isolation.

## Steps

1. **Read the graph.** Read the spec and every ticket. Compute the frontier. Check that frontier tickets have disjoint `Owns` sets; if two collide, run them in sequence and tell the user the `to-tickets` breakdown missed it.

2. **Explore once (optional).** If several tickets need the same exploration, dispatch one explorer subagent to write notes to `.scratch/<spec-slug>/notes/`. Implementers get a pointer to the notes, not a copy.

3. **Dispatch implementers.** One fresh subagent per frontier ticket, in the background, each with a fresh context window and a brief in the `delegate` format. `implement` is user-invoked, so no agent can fire it through the Skill tool: the brief's goal reads "Follow `C:/Users/hibub/workspace/_kit/skills/implement/SKILL.md` for <ticket path>." The brief names the worktree base (the integration branch tip) and the ticket's `Owns` set as the only paths it may edit.

4. **Merge as each finishes.** Read the ticket's `## Report` and `## Evidence`, not the subagent's whole transcript. Git mode: merge its branch into the integration branch, run the check command on the result, and resolve conflicts yourself or with a fresh merger subagent. Shared mode: run the check command.

5. **Advance the frontier.** Each `done` ticket may unblock others: dispatch them. A `blocked` report with a decision for the user goes to the user now; keep the unaffected frontier moving meanwhile.

6. **Review the whole.** When every ticket is done, call the Skill tool with "two-axis-review" on the integration branch against the spec. Fix all hard findings in one fresh implementer subagent.

7. **Validate the whole.** Call the Skill tool with "verify-gate" against the spec's Verification Plan: the end-to-end rows (E3 and up) are exactly what per-ticket evidence cannot cover.

8. **Close.** Report the integration branch, each ticket's status, the Verification Plan rows that reached their level, and every UNVERIFIED row. Clean up worktrees. Never merge into the main branch or push without the user's word.
