---
name: retro
description: Look back over a session and propose improvements to the agents' environment (checks, standards, pointers, tooling, or the workspace kit itself), most severe first.
disable-model-invocation: true
argument-hint: "Which session to look at (default: this one)"
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/retro
---

You are proposing improvements to the coding agents' **environment**, not the code, so the next run starts from a better place. This is stage 7 of `C:/Users/hibub/workspace/_kit/protocols/lifecycle.md`.

## Steps

1. Call the Skill tool with "writing-for-agents" for the writing rules any proposed doc change must follow.

2. **Read the primary source**: the session the user names, else this one. For a past session, find its transcript under `C:/Users/hibub/.claude/projects/` rather than relying on memory.

3. **Hunt for candidates** in these categories:

   - **Navigation**: did finding the right file take long? Would a **navigation pointer** in `docs/agents/workflow.md` or a CLAUDE.md line fix it? _Use when_ the agent searched for something more than once.
   - **Automated checks**: could a check have caught a mistake the agent made? Read the project's check command first: a check that exists but is unwired or broken is the finding. A project with no check command at all is always a finding. _Use when_ a mistake was mechanical. Hand the fix to the `guardrail` skill.
   - **Coding standards**: should the reviewer enforce a new rule, or drop or clarify one? Classify first: a **mechanical** violation gets a deterministic check (`guardrail`); only a **judgement call** goes in `CODING_STANDARDS.md`. _Use when_ `two-axis-review` missed something.
   - **Evidence gaps**: did anything get called done below its evidence level, or did a whole class of claim have no way to be verified (no run command, no launch config, no device harness)? _Use when_ `verify-gate` produced UNVERIFIED rows.
   - **Protocol breakdowns**: a brief without a checkable "Done when", a worker that made a user decision, two agents editing one file, a report without evidence. _Use when_ more than one agent worked.
   - **Steering bloat and no-ops**: instructions in CLAUDE.md that belong in a check, a skill, or nowhere; lines that don't change behaviour. _Use when_ instruction files are long.
   - **Tool economy**: expensive or repeated tool calls that a script or a narrower command would replace.
   - **Information access**: a log, server output, or device signal the agent needed and couldn't reach.

4. **Place each fix at the right level.** If it would help every project in the workspace (a skill gap, a lifecycle gate, a protocol rule), propose it as a change to the kit at `C:/Users/hibub/workspace/_kit/`. If it is specific to this project, propose it for the project.

5. **Present candidates by severity**, each with the evidence from the session, the proposed change, and where it goes. Wait for the user to accept or reject each one.

6. **Apply what was accepted.** After any edit to the kit, run `python -I C:/Users/hibub/workspace/_kit/scripts/check_kit.py` and fix what it reports.

Done when every candidate is accepted and applied, or rejected, and the kit check passes if the kit was touched.

## Reference: where steering belongs

- `CLAUDE.md` is loaded into every agent's context: use it sparingly, mostly for pointers. The workspace `CLAUDE.md` is loaded into **every project's** sessions, so it earns the hardest pruning of all.
- `docs/agents/workflow.md` holds per-project facts the kit skills need.
- `CODING_STANDARDS.md` is read during review, not implementation: the reviewer has the least context pressure, so standards belong on its side.
- Skills hold procedures and reference reached on demand.
- Checks hold everything a machine can decide.
