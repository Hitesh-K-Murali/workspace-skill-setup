# Workspace kit

One design → develop → test → validate system for every project under `C:/Users/hibub/workspace/`, built from [mattpocock/skills](https://github.com/mattpocock/skills) and customised for this workspace (see `UPSTREAM.md` for what changed and why).

Versioned in the private GitHub repository `Hitesh-K-Murali/workspace-skill-setup`, checked out at `C:/Users/hibub/workspace/_kit`. Every skill in `~/.claude/skills` is a link into `skills/` here, so committing here backs up the skills Claude actually uses. (`Hitesh-K-Murali/claude-backup` is a separate, older snapshot of a retired machine's Claude setup.)

Small, composable skills that hand control to you rather than owning the process: you choose the flow, the skills hold the discipline, and gates decide when a stage is done.

## How it reaches every project

| Piece | Mechanism | Why |
|---|---|---|
| `workspace/CLAUDE.md` | Claude Code loads `CLAUDE.md` from every parent directory; the versioned copy is `templates/workspace-CLAUDE.md` (edit both, or copy it back over the live one) | Inherited by every project automatically, git repo or not |
| `_kit/skills/*` | Junctioned into `~/.claude/skills/` by `scripts/link-skills.ps1` | Skill discovery stops at a repo's root, so workspace-level `.claude/skills` would vanish the moment a project gets its own git repo |
| `<project>/docs/agents/workflow.md` | Written once per project by `/kit-init` | Per-project facts: tracker, design doc, check/run commands, commit policy |

## Install

```bash
powershell -ExecutionPolicy Bypass -File C:/Users/hibub/workspace/_kit/scripts/link-skills.ps1
```

Then restart Claude Code sessions so they pick the skills up. `-DryRun` previews; `-Unlink` removes only the kit's own links.

## Start here

Type `/kit` and describe the situation. It routes you onto the lifecycle in [protocols/lifecycle.md](protocols/lifecycle.md):

```
/kit ─► /grill ─┬─► /to-spec ─► /to-tickets ─► /implement (per ticket) ─┐
                │                              /implement-spec (parallel)┤
                └─► /implement (small change, same context) ─────────────┤
                                                                          ▼
          tdd ─► two-axis-review ─► verify-gate (evidence ladder) ─► /retro
detours:  spike (logic | UI | measure)   research-notes
on-ramps: diagnose (bugs)   /wayfinder (foggy efforts)   /learn-feature   /new-pipeline
upkeep:   /deepen (every few days)   correctives: /wait-what
```

## Skills

**You type these** (user-invoked, zero context cost): `/kit`, `/kit-init`, `/grill`, `/to-spec`, `/to-tickets`, `/implement`, `/implement-spec`, `/wayfinder`, `/retro`, `/handoff`, `/learn-feature`, `/new-pipeline`, `/deepen`, `/wait-what`.

**The agent reaches for these** (model-invoked; you can type them too): `grilling`, `domain-modeling`, `design-doc`, `codebase-design`, `tdd`, `verify-gate`, `two-axis-review`, `diagnose`, `spike`, `research-notes`, `delegate`, `guardrail`, `writing-for-agents`.

## Layout

```
_kit/
├── protocols/lifecycle.md   ← stages, gates, shortcuts, project layout
├── skills/<name>/SKILL.md   ← the skills (plus reference files they disclose)
├── templates/               ← what /kit-init writes into a project
├── pipelines/               ← workspace-wide pipelines from /new-pipeline
├── scripts/
│   ├── check_kit.py         ← validates the kit; run after every change
│   └── link-skills.ps1      ← installs the skills for every project
├── UPSTREAM.md              ← kit skill ↔ upstream map, re-sync steps
└── LICENSE-mattpocock-skills
```

## Changing the kit

Edit the files here, never the junctioned copies in `~/.claude/skills`, which are the same files anyway. `/retro` proposes kit changes when a lesson applies to every project. After any change:

```bash
python -I C:/Users/hibub/workspace/_kit/scripts/check_kit.py
```

Adding or renaming a skill: run `link-skills.ps1` again, add a row to the `kit` router and to `UPSTREAM.md`, and follow the `writing-for-agents` skill's kit conventions.
