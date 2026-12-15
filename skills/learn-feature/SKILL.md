---
name: learn-feature
description: Learn how a feature or subsystem in this codebase works through reverse grilling. The agent maps it, then quizzes you and checks every answer against the code.
disable-model-invocation: true
argument-hint: "The feature or subsystem to learn"
metadata:
  upstream: "mattpocock/skills@4ae2317 skills/productivity/teach and skills/productivity/grilling (inverted)"
---

# Learn a feature

**Reverse grilling**: in `/grill` the agent asks and the user decides; here the agent asks and **the code decides**. The user's answers are checked against the source, so understanding is earned rather than read. Fluency (nodding along to an explanation) feels like mastery but fades; retrieval (answering from memory, then being corrected) is what sticks.

State lives in `docs/learning/<feature-slug>/` in the project, so the learning continues across sessions.

## 1. Mission

Ask, in one exchange, what the feature is and **why** the user wants to know it: to debug it, extend it, review it, or own it. The mission decides depth and which questions matter. If `docs/learning/<feature-slug>/record.md` already exists, read it and resume from its frontier instead.

## 2. Map (facts are your job)

Dispatch an explorer subagent with a fresh context window (call the Skill tool with "delegate" for the brief) to trace the feature and write `docs/learning/<feature-slug>/map.md`:

- Entry points, and the call tree or data flow from trigger to effect.
- The modules involved and the **interface** of each (what a caller must know).
- Invariants, ordering constraints, failure modes, and where each is enforced.
- The tests that cover it, and what is untested.
- Every claim pinned to `path:line`, in `GLOSSARY.md` vocabulary.

Read the map yourself and check a few of its claims against the code before teaching from it.

## 3. Orient

Show the user one screen, no more: the smallest visual that makes the shape clear (a call tree, a sequence diagram, or a flow), plus five to nine key terms with one-line definitions. No walkthrough yet; the questions do the teaching.

## 4. Grill in rounds

Each round asks three to five numbered questions, mixing these kinds:

| Kind | Example |
|---|---|
| **Recall** | "Which module decides a photo may be deleted from the phone?" |
| **Mechanism** | "Why does the server write to `.incoming` before moving the file?" |
| **Prediction** | "The laptop sleeps mid-upload. What does the phone see, and what is on disk?" |
| **Transfer** | "Where would you add a per-device upload quota, and what would you test?" |

Give no hints inside the question. Wait for answers. Then, for each answer, give a verdict (**right**, **partly**, or **wrong**), the correction, and the `path:line` that proves it. For a prediction question, when it is cheap, **run it** (a test, a REPL call, a curl) so the code is the referee, not you.

Move the next round toward the user's edge: past what they got right, back to what they got wrong, phrased differently. Start each later session with one or two questions from earlier rounds, because spaced retrieval builds retention.

## 5. Record

After each round, update `docs/learning/<feature-slug>/record.md`:

- **Understood**: concepts the user answered right, with the date.
- **Corrected misconceptions**: what they believed, what is true, and the `path:line`. These are the most valuable lines in the file.
- **Open questions** that surfaced. Some will be gaps in the code or docs, not in the user. Offer to act on each: a fuzzy term goes to `domain-modeling`, a suspected bug to `diagnose`, a missing test to a ticket.

## Done

Done when the user answers a prediction question and a transfer question right on the first try, or decides to stop; either way the record states where they stand, so the next session resumes there.
