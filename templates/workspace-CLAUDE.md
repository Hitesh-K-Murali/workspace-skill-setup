# Workspace

Every project here follows the kit at `_kit/` (`_kit/README.md`). This file loads into every session, so it holds pointers only.

- **Lifecycle**: design → specify → segment → develop → review → validate → learn, each stage ending on a checkable gate (`_kit/protocols/lifecycle.md`). Unsure which flow fits? The user types `/kit`.
- **Project frame**: read the project's `docs/agents/workflow.md` before kit work (tracker, design doc, glossary, check/run commands, commit policy). Missing: use the lifecycle file's defaults and suggest `/kit-init` once.
- **Shared language**: name domain concepts with the project's glossary terms (`GLOSSARY.md`, or the section `workflow.md` names), never its _Avoid_ synonyms. Prefer one precise term over a paraphrase.
- **Done** means `verify-gate` passed: every claim has evidence at its level, or is reported UNVERIFIED.
- **Design docs** carry status tags (`[DECIDED] [PROPOSED] [OPEN] [STRUCK] [MEASURE] [PARKED]`); agents propose, the owner decides.
- **Large docs** (over ~1,000 lines): read the table of contents, then grep and read only the sections needed.
- **Other agents**: brief, claim and report per the `delegate` skill; reviews and exploration run in fresh-context subagents.

## Environment

Windows 11, PowerShell by default, Git Bash available. `gh` is not installed: use plain `git`. Python 3.9 on PATH; run scripts that read received or downloaded data with `python -I`. `_upstream/` holds read-only reference clones; customise only in `_kit/`.
