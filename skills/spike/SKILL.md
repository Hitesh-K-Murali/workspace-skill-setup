---
name: spike
description: Throwaway code that answers one question (logic, UI, or a measurement against a threshold). Use when a design question is hard to settle on paper, or a [MEASURE] claim needs numbers.
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/prototype
---

# Spike

A spike is **throwaway code that answers one question**. The question decides the shape, and the **verdict** is the deliverable: the code is evidence for it.

## Pick a branch

| The question | Branch | Artifact |
|---|---|---|
| "Does this logic / state model / protocol hold up?" | [LOGIC.md](LOGIC.md) | One shareable HTML file driving a pure module through hard cases |
| "What should this look like?" | [UI.md](UI.md) | Several radically different variants on one route |
| "Is it fast / small / reliable enough? Does it work on the real device or network?" | [MEASURE.md](MEASURE.md) | A runnable harness plus a results table against a threshold |

The branches produce very different artifacts, so getting this wrong wastes the spike. If the question is ambiguous and the user is away, pick the branch that matches the surrounding code (a backend module: logic; a page: UI; a `[MEASURE]` tag or a number in the question: measure) and state the assumption at the top of the spike.

## Rules for every branch

1. **State the question first**, in one sentence, with the answer format: a choice ("A or B") or a threshold ("p95 under 8 s"). A spike without a stated question answers nothing.
2. **Throwaway, and clearly marked.** If the project has a `prototypes/` folder, the spike goes in `prototypes/<name>/` with a `README.md`; otherwise next to the code it is for, named so a reader can see it is a spike. Follow the project's existing conventions.
3. **Trivial to run.** One command (`python prototypes/<name>/server.py`, a double-clicked HTML file). If it runs as a server, add it to `.claude/launch.json` so it can be previewed.
4. **No persistence by default.** State lives in memory unless persistence is the question. Throwaway data goes in the session scratchpad or a folder named so it is obviously disposable; never commit received data, secrets, or pairing tokens.
5. **Skip the polish.** No tests, no error handling beyond what makes it run, no abstractions.
6. **Surface the state.** Print or render the full relevant state after every action or variant switch.
7. **Write the verdict back.** The README holds: the question, how to run it, the result (with numbers for measure), and the verdict. Then fold the verdict into its source of truth: the design doc (tag change plus decision-log row; call the Skill tool with "design-doc"), the spec, or the ticket. In a git repo, keep the spike on a `spike/<name>` branch out of main and point to it; otherwise it stays in `prototypes/` with its README.

Done when the README states a verdict and the verdict is written back where the decision lives.
