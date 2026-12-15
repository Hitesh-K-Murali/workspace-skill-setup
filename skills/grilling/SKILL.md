---
name: grilling
description: Relentless interview that walks a plan's design tree until every branch is resolved. Use when a plan needs stress-testing, the user says grill, or another skill needs the interview.
metadata:
  upstream: mattpocock/skills@4ae2317 skills/productivity/grilling
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round.

## Facts are yours, decisions are theirs

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (files, tools, docs, the design doc), dispatch a sub-agent with a fresh context window to find it (call the Skill tool with "delegate" for the brief format). Don't block on it: only the questions downstream of a running exploration wait; ask the rest of the frontier now. Never ask the user for anything you could look up.

The _decisions_ are the user's: put each to them and wait. A recommendation is not a decision until they accept it.

## Questions talk cannot settle

Some branches only close with a runnable answer: a number ("is the upload fast enough on mobile data?") or a feel ("does this state model handle a resumed upload?"). Don't argue them. Name the branch as a **detour** (a `spike` for code, `research-notes` for documentation facts), tag it `[MEASURE]` or `[OPEN]`, and grill the rest of the tree around it.

## Done

The session is done when the frontier is empty: every branch visited, nothing silently assumed, every unsettleable branch named as a detour. Then present the shared understanding as a numbered list of decisions plus the open detours, and do not act on it until the user confirms it.
