# Handoff format

A **handoff** is a portable file that seeds a fresh session somewhere else: a new session, another harness, a colleague, another directory. It turns this session (a **primary source**) into a summary (a **secondary source**), so it carries only what the next session cannot get from pointers.

Save it to `.scratch/handoffs/YYYY-MM-DD-<slug>.md` in the project. Outside any project, use the OS temp directory (`%TEMP%` on Windows) and give the full path.

```
# Handoff: <title>

**From:** <session or agent name>, YYYY-MM-DD
**For:** <what the next session will do, in one sentence>

## State

Where the work stands, in three to six bullets. Each says what is true and how you know: evidence, not hope ("upload resumes after Wi-Fi drop: seen in E3 run, see ticket 04 Evidence").

## Decisions made

Decisions settled in this session that are written nowhere else, each with its reason. Anything already in the design doc, an ADR, a spec, or a ticket is a pointer here, not a restatement.

## Open

Questions still open, each marked **user decision** or **fact to find**.

## Pointers

Paths and refs the next session should read first, in reading order: spec, tickets, notes, design-doc sections, branches, commits.

## Next step

The single first thing to do, concrete enough to start without asking.

## Suggested skills

Which skills the next session should call the Skill tool for (model-invoked), or tell the user to type (user-invoked).
```

Redact secrets, tokens, pairing codes and personal data: the file may travel.
