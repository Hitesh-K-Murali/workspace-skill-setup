# Upstream

The kit is derived from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, see `LICENSE-mattpocock-skills`) at commit `4ae2317ddb22b046e26455e4f9c9b3aaaf62212d`, cloned read-only at `C:/Users/hibub/workspace/_upstream/mattpocock-skills`.

## Re-syncing

1. `git -C C:/Users/hibub/workspace/_upstream/mattpocock-skills pull`
2. `git -C C:/Users/hibub/workspace/_upstream/mattpocock-skills log --oneline 4ae2317..HEAD -- skills/`, to see which upstream skills moved.
3. For each kit skill whose **Upstream** path changed, diff the upstream file against the kit file, port what still fits, and keep the **Kit changes** below intact.
4. Bump the SHA here and in each touched skill's `metadata.upstream`, then run `scripts/check_kit.py`.

## Map

| Kit skill | Upstream | Kit changes |
|---|---|---|
| `kit` | `engineering/ask-matt` | Situation table; routes onto `protocols/lifecycle.md` stages |
| `kit-init` | `engineering/setup-matt-pocock-skills` | One `docs/agents/workflow.md`; local tracker default; detects design docs by status tag; records check/run/commit policy |
| `grill` | `engineering/grill-with-docs` | Also loads `design-doc` when a living design doc exists; names the lifecycle gate |
| `grilling` | `productivity/grilling` | Unsettleable branches become tagged detours; closes with a decision list |
| `domain-modeling` | `engineering/domain-modeling` | Reuses a design doc's glossary section; ADR rows mirrored into the decision log |
| `design-doc` | none (new) | Status tags, append-only decision log, `[MEASURE]` → spike, one living file |
| `codebase-design` | `engineering/codebase-design` | Unchanged |
| `to-spec` | `engineering/to-spec` | Design-doc footing check; Seams and Verification Plan sections; local tracker |
| `to-tickets` | `engineering/to-tickets` | Segmentation: `Seam`, `Verify`, `Owns`, `Mode` per ticket; disjoint-`Owns` frontier rule |
| `implement` | `engineering/implement` | Claim, `Owns` discipline, `verify-gate`, commit policy, report in `delegate` format |
| `implement-spec` | `engineering/implement-spec` | Worktree vs shared-checkout modes; briefs via `delegate`; whole-spec validation |
| `tdd` | `engineering/tdd` | Seen-red rule; Python examples; spec-named seams count as agreed |
| `verify-gate` | none (new) | Evidence ladder E0 to E5; Evidence table; UNVERIFIED reporting |
| `two-axis-review` | `engineering/code-review` | Renamed (built-in clash); no-git fallback; glossary drift is a Standards finding |
| `diagnose` | `engineering/diagnosing-bugs` | Renamed; bug log for long hunts; PowerShell HITL template; ends at `verify-gate` and `/retro` |
| `spike` | `engineering/prototype` | Renamed (built-in clash); new MEASURE branch; verdict write-back to design doc |
| `research-notes` | `engineering/research` | Renamed; fixed output shape with As-of date and Unknowns |
| `delegate` | none (new; pattern from `implement-spec`, `in-progress/chief-of-staff`) | Roles, brief and report formats, channels, claims; owns `PHASE-BOUNDARIES.md` and `HANDOFF-FORMAT.md` |
| `handoff` | `productivity/handoff` | Saves to `.scratch/handoffs/`; format owned by `delegate` |
| `wayfinder` | `engineering/wayfinder` | Local tracker inlined; seeds from design-doc `[OPEN]`/`[MEASURE]`; `spike` ticket type |
| `retro` | `engineering/retro` | Evidence-gap and protocol-breakdown categories; can target the kit itself; runs `check_kit.py` |
| `learn-feature` | none (new; inverts `productivity/grilling`, borrows `productivity/teach`) | Reverse grilling checked against code; learning record |
| `new-pipeline` | none (new; vocabulary from `in-progress/loop-me`) | Stage/actor/gate spec; encode by actor; dry run |
| `guardrail` | none (new; from `retro`'s automated-checks category) | One check command; enforcement ladder; seen-red rule |
| `deepen` | `engineering/improve-codebase-architecture` | Renamed; no-git hot-spot fallback (mtimes, open tickets); flags spike code imported by production; ends in a recorded decision |
| `wait-what` | `productivity/wait-what` | Points at the glossary `workflow.md` names; must come back shorter |
| `writing-for-agents` | `productivity/writing-for-agents` | Kit conventions section in `SKILL-MECHANICS.md` |

## Not adopted

| Upstream | Why |
|---|---|
| `grill-me` | Every kit session runs in a project directory, so `grill` (stateful) always applies |
| `triage` | Solo workspace: no incoming issue stream yet. Revisit if a project gets external reporters |
| `pr` | `gh` is not installed; its door/blast-radius idea lives on in `implement`'s commit line |
| `wizard` | Covered for now by the HITL templates in `diagnose`; adopt if credential/provisioning walkthroughs recur |
| `teach`, `to-questionnaire` | General-purpose; install upstream directly if wanted, they don't depend on the kit |
| `misc/*`, `in-progress/*` | Frozen or beta upstream |
