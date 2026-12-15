---
name: kit
description: Ask which workspace flow or skill fits your situation. A router over the workspace kit.
disable-model-invocation: true
argument-hint: "What are you trying to do?"
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/ask-matt
---

# Kit

You don't remember every skill, so ask.

Read `C:/Users/hibub/workspace/_kit/protocols/lifecycle.md` first: it holds the stages and gates this router routes onto. Before stating what a skill does or recommending a stage be skipped, read that skill's `SKILL.md` under `C:/Users/hibub/workspace/_kit/skills/`: the summaries here are orientation only.

If the user described a situation, match it to **one** row, then answer in three lines: the flow, the first thing to type, and the gate that ends the flow. If nothing matches, say so and show the table.

## Situations

| Situation | Flow | Start with |
|---|---|---|
| A feature or change you can hold in one session | Main flow | `/grill` |
| A huge, foggy effort: greenfield, a version milestone, a design doc full of `[OPEN]` | Wayfinding | `/wayfinder` |
| Something is broken, flaky, or slow | Diagnose | say "diagnose this" (the `diagnose` skill fires) |
| A `[MEASURE]` claim, or "does this actually work on a real device / network?" | Spike | say "spike this" (`spike`, measure branch) |
| A design question that is hard to settle on paper (state model, UI) | Spike | `spike` (logic or UI branch) |
| You need facts from docs or source code before deciding | Research | `research-notes` |
| "How does X in this codebase work?" | Learn | `/learn-feature` |
| A recurring process to automate (CI, release, review cadence, a multi-agent workflow) | Pipeline | `/new-pipeline` |
| The agent keeps making the same mechanical mistake | Guardrail | `guardrail`, or `/retro` after the session |
| A spare moment; the code is getting harder to change or test (every few days) | Upkeep | `/deepen` |
| The agent's last message didn't land, or it's using 20 words where 1 will do | Corrective | `/wait-what` |
| Moving work to another session, harness, or person | Handoff | `/handoff` |
| A new project in the workspace, or one never set up | Setup | `/kit-init` |

## The main flow

1. **`/grill`**: sharpen the idea by interview; terms land in `GLOSSARY.md`, hard decisions in ADRs, design-doc tags update in place.
2. **Detours** when a question needs a runnable answer: `spike` (logic, UI, or measure) or `research-notes`. The verdict comes back into the grilling.
3. **Branch: multi-session build?**
   - **Yes**: `/to-spec`, then `/to-tickets` (tracer bullets with blocking edges, seams, verify commands, `Owns` sets). Then `/implement` one ticket per fresh session, or `/implement-spec` to run the frontier in parallel.
   - **No**: `/implement` right here, in the same context.
4. Every implementation drives `tdd`, closes with `two-axis-review`, and passes `verify-gate` before anyone says "done".
5. **`/retro`** turns what went wrong into environment changes: checks, standards, pointers, or kit edits.

Keep 1 to 3 in one unbroken context. For "should I continue, start fresh, hand off, use a subagent, or compact?", call the Skill tool with "delegate" and follow its PHASE-BOUNDARIES.md.

## Model-invoked skills

These fire on their own when a task fits; type them to force one.

| Skill | Leading word | Reach for it when |
|---|---|---|
| `grilling` | design tree, frontier | the interview primitive under `/grill`, `/wayfinder`, `/new-pipeline` |
| `domain-modeling` | glossary, ADR | the words, not the process, are the problem |
| `design-doc` | status tags | reading or writing a living design doc |
| `codebase-design` | deep module, seam | shaping a module's interface |
| `tdd` | red-green, tracer bullet | building behaviour test-first |
| `verify-gate` | evidence ladder | before claiming anything works |
| `two-axis-review` | Standards vs Spec | reviewing a diff |
| `diagnose` | tight, red-capable loop | a bug that resists a first glance |
| `spike` | throwaway answer | a question code can answer faster than talk |
| `research-notes` | primary source | reading legwork, as a background agent |
| `delegate` | brief, report, claim | dispatching or coordinating any other agent |
| `guardrail` | one check command | turning a rule into a deterministic check |
| `writing-for-agents` | context pointer | writing a skill, CLAUDE.md, or agent-facing doc |

## Precondition

`/kit-init` once per project writes `docs/agents/workflow.md`. Without it, skills fall back to the defaults at the bottom of the lifecycle file.
