---
name: kit-init
description: Set up a workspace project for the kit: its tracker, design doc, domain docs, and check/run commands, written to docs/agents/workflow.md. Run once per project.
disable-model-invocation: true
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/setup-matt-pocock-skills
---

# Kit init

Write the per-project configuration the kit skills read: `docs/agents/workflow.md`, plus a short block in the project's `CLAUDE.md` pointing at it.

This is a prompt-driven skill, not a script. Explore, present what you found, confirm with the user, then write.

## 1. Explore

Read what exists; assume nothing. Do the legwork in one pass:

- **Git**: is it a repo (`git rev-parse --show-toplevel`)? Remotes (`git remote -v`)? Is `gh` or `glab` on PATH (try both PowerShell `Get-Command` and Bash `command -v`)?
- **Instruction files**: `CLAUDE.md` / `AGENTS.md` at the project root; an existing `## Agent workflow` block; an existing `docs/agents/workflow.md`.
- **Design docs**: grep the project's Markdown for the status tags (`\[(DECIDED|PROPOSED|OPEN|STRUCK|MEASURE|PARKED)\]`). The file with the most hits is the likely living design doc. If several drafts exist, list them with sizes and dates.
- **Domain docs**: `GLOSSARY.md`, `GLOSSARY-MAP.md`, `docs/adr/`, legacy `CONTEXT.md`.
- **Tracker signs**: `.scratch/`, `docs/issues/`, a GitHub remote.
- **Tooling**: `package.json` scripts, `pyproject.toml`, `requirements*.txt`, `Cargo.toml`, `go.mod`, `Makefile`, `scripts/check.*`, CI workflows, `.claude/launch.json` (preview servers), `.claude/settings.json` (hooks).
- **Prototypes**: a `prototypes/` folder and whether each one has a README holding a question and a verdict.

## 2. Present findings and ask

Summarise present and missing in a short table. Then take the sections one at a time: one section, one answer, then the next. Lead each with the recommended answer so the user can accept it in a word. Skip a section entirely when exploration already settled it.

**A. Issue tracker.** Recommend **local** (`.scratch/`) unless `gh` works and a GitHub remote exists, in which case offer GitHub. Local is the right default in this workspace: `gh` is not installed by default, and local tickets double as the async channel between agents (see the `delegate` skill).

**B. Living design doc.** If exploration found one, propose it by path. If several drafts exist, ask which one is live; the others are history. Recommend keeping one living file rather than a new file per draft.

**C. Verification commands.** Propose the **check** command (fast lint + types + unit), the **full test** command, and the **run** command (a `.claude/launch.json` name, a CLI invocation, or a server command). If no check command exists, say so plainly and recommend creating one later with the `guardrail` skill; write `none yet` rather than inventing one.

**D. Commits.** Ask whether agents should commit per ticket (`per-ticket`), ask first (`ask`, the recommended default), or never commit (`never`). Skip when the project is not a git repo, and record `never (not a git repo)`.

**E. Domain docs.** Default to single-context without asking. Offer multi-context only if the project has several independent packages with their own sources. If the design doc already holds a glossary section, propose it as the glossary (by path and section) instead of a separate `GLOSSARY.md`: one source of truth for the language.

**F. Large docs.** For any instruction or design doc over ~1,000 lines, add a `## Project notes` line naming its table of contents and the grep patterns that find its sections, so no session loads it whole.

## 3. Confirm

Show the draft `docs/agents/workflow.md` (from `C:/Users/hibub/workspace/_kit/templates/workflow.md`) filled with the answers, and the `CLAUDE.md` block (from `C:/Users/hibub/workspace/_kit/templates/project-claude-block.md`). Let the user edit before writing.

## 4. Write

- **Pick the instruction file**: edit `CLAUDE.md` if it exists, else `AGENTS.md` if it exists. If neither exists, create `CLAUDE.md` (the workspace standard).
- If an `## Agent workflow` block already exists, update it in place; never duplicate it or touch the surrounding sections.
- Write `docs/agents/workflow.md`. Anything learned in exploration that no config file states (a gotcha, an unwritten convention) goes under `## Project notes`.
- Create nothing else. `GLOSSARY.md`, `docs/adr/`, `.scratch/` and the rest are created lazily by the skills that own them.

## 5. Done

Done when `docs/agents/workflow.md` exists with every section filled or explicitly marked `none yet`, and the instruction file points at it. Tell the user which commands are still `none yet`, and that `/kit` routes them from here.
