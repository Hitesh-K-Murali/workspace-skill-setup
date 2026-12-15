---
name: new-pipeline
description: Design a repeatable pipeline (CI flow, release routine, review cadence, data job, or multi-agent workflow) by interview, then encode it as scripts, checks, and skills and dry-run it once.
disable-model-invocation: true
argument-hint: "The process to turn into a pipeline"
metadata:
  upstream: mattpocock/skills@4ae2317 skills/in-progress/loop-me (vocabulary)
---

# New pipeline

A **pipeline** is a recurring process made explicit: a trigger, then **stages**, each ending on a **gate**. The kit's own lifecycle is one; this skill builds others, for a project or for the whole workspace.

## Vocabulary

Reach for these when a pipeline needs them; mandate none. A pipeline needs no AI, no checkpoint and no schedule unless the grilling shows it does.

- **Trigger**: what starts a run: an **event** (a commit, a new file in a folder, a ticket set to `ready`) or a **schedule**. Prefer events.
- **Stage**: one step, with one **actor**: a **script** (deterministic), an **agent** (judgement over text or code), or a **human** (a decision, a device, a credential).
- **Gate**: the checkable condition that ends a stage, with its evidence (see `verify-gate`).
- **Checkpoint**: a stage whose actor is the human. **Push right**: put checkpoints as late as possible, so the human is asked once with everything prepared.
- **Brief**: what a checkpoint shows: a decision-ready summary with a link to the asset, never the raw output.
- **Failure path**: what happens when a gate fails: retry, stop and notify, or route to a human.

## Steps

1. **Grill.** Call the Skill tool with "grilling", aimed at the vocabulary above. Grill until an implementer could build the pipeline without asking a single question. Push every stage you can toward a script: a deterministic stage is cheaper, faster, and never drifts.

2. **Write the spec.** A workspace-wide pipeline goes to `C:/Users/hibub/workspace/_kit/pipelines/<name>.md`; a project pipeline goes to `<project>/docs/pipelines/<name>.md`. Use the template below.

3. **Encode each stage by actor.**
   - **Script** stages go in `scripts/` (PowerShell or Python; this workspace runs on Windows). A stage that enforces a rule: call the Skill tool with "guardrail".
   - **Agent** stages become a skill (call the Skill tool with "writing-for-agents" first), dispatched with `delegate` briefs. A scheduled agent stage can use the `schedule` skill or a scheduled task; say which.
   - **Human** stages become a HITL script (the `diagnose` skill's template) or a checklist in the brief.

4. **Dry-run it once** end to end on a real input, and call the Skill tool with "verify-gate" to record that each gate fired as specified, including one forced failure.

Done when the spec exists, every stage is encoded, and the dry run's evidence shows each gate passing and one gate failing correctly.

<pipeline-template>

# Pipeline: <name>

**Scope:** workspace | <project>
**Trigger:** <event or schedule>
**Owner:** <who is notified on failure>

## Stages

| # | Stage | Actor | Action | Gate (evidence) | On failure |
|---|---|---|---|---|---|
| 1 | <name> | script | <what it does> | <checkable condition> | <retry, stop, route> |

## Checkpoints

Each human stage: what its brief shows, and what decision it asks for.

## Artifacts

What each run leaves behind, and where.

## Failure modes

What can go wrong across stages (partial runs, concurrent runs, stale inputs) and how the pipeline handles each.

## Encoding

Where each stage lives: script paths, skill names, schedules, hooks.

</pipeline-template>
