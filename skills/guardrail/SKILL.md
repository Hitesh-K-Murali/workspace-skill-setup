---
name: guardrail
description: Turn a rule or a repeated mechanical mistake into a deterministic check in the project's one check command. Use when a mistake recurs, a retro proposes a check, or no check exists.
---

# Guardrail

Agents thrive in a **pit of success**: an environment where the wrong thing fails loudly and fast. A rule a machine can decide belongs in a check, not in CLAUDE.md. Prose is for judgement calls only.

## One check command

Every project exposes **one** check command, recorded in `docs/agents/workflow.md` under Verification. It runs in under about 60 seconds, prints only failures, and exits non-zero on any failure. On this workspace's Windows machines the usual shape is `scripts/check.ps1` (or a `package.json` / `pyproject.toml` script) calling each check in turn:

```powershell
# scripts/check.ps1: every fast check, in order; exit non-zero on the first failure
$ErrorActionPreference = 'Stop'
$checks = @(
    { python -m compileall -q prototypes }       # syntax
    { python -m unittest discover -s tests -q }  # unit tests
)
foreach ($c in $checks) { & $c; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE } }
```

If the project has none, creating it is the first guardrail.

## The enforcement ladder

Pick the **cheapest rung that can decide the rule**. Higher rungs are stronger and earlier.

1. **Type system or schema**: make the wrong state unrepresentable.
2. **Linter rule**: the project's existing linter, or a custom rule for it.
3. **Test** at a seam: for behavioural rules ("deletion never precedes a verified hash").
4. **Filesystem or repo lint script**: for structure ("every `prototypes/*/` has a README with a Verdict line", "no `.athithy-token` or `received/` files tracked").
5. **Git pre-commit hook** running the check command, in a git repo.
6. **Claude Code hook** (`PreToolUse` / `PostToolUse` in the project's `.claude/settings.json`): for rules about *agent actions* rather than code, such as blocking `git push --force` or running the check command after edits. Call the Skill tool with "update-config" to edit settings.
7. **Written standard** in `CODING_STANDARDS.md`: judgement only, enforced by `two-axis-review`.

## Steps

1. **State the rule** in one sentence, and classify it: **mechanical** (a fixed pattern a program can decide) or **judgement**. Judgement goes to rung 7 and you are done.
2. **Pick the rung** from the ladder and say why the cheaper rungs can't decide it.
3. **Write the check.**
4. **See it go red.** Run it against the original mistake (or reintroduce the mistake in a scratch copy) and show it failing with a message that tells the agent how to fix it. A check that has never failed proves nothing.
5. **See it go green** on the corrected code.
6. **Wire it** into the check command and record it in `workflow.md`.
7. **Workspace-wide?** A check that every project should run goes into `C:/Users/hibub/workspace/_kit/scripts/` and is referenced from each project's check command; say so to the user rather than copying it into each project.

Done when the check runs inside the project's check command, has been seen red on the mistake and green on the fix, and its failure message names the fix.
