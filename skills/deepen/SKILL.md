---
name: deepen
description: Survey the codebase for deepening opportunities (shallow modules to make deep), present them as a visual HTML report, then grill through the one you pick. Run every few days.
disable-model-invocation: true
argument-hint: "Optional: a module, subsystem, or pain point to focus on"
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/improve-codebase-architecture
---

# Deepen

Agents speed up coding, so they speed up entropy too. This is the periodic counter-move: surface architectural friction and propose **deepening opportunities**, refactors that turn shallow modules into deep ones, for testability and AI-navigability. It is a survey, not a rescue: it hands you candidates, and you pick.

Call the Skill tool with "codebase-design" for the vocabulary (**module**, **interface**, **depth**, **seam**, **adapter**, **leverage**, **locality**) and its principles (the deletion test, "the interface is the test surface", "one adapter means a hypothetical seam, two means a real one"). Use those terms exactly: never "component", "service", "API", or "boundary".

The glossary (`GLOSSARY.md`, or the glossary section `docs/agents/workflow.md` names) gives good seams their names. ADRs and `[DECIDED]` design-doc items record choices this survey does not re-litigate.

## 1. Explore

**Scope before you scan (YAGNI).** Deepening pays off by making *future* changes easier, so weight the areas that change most.

- If the user named a direction, take it and skip the rest of this list.
- In a git repo, walk back the history (`git log --oneline --stat -n 100`) for hot spots: files and areas that keep coming up.
- Without git, use recent modification times (`Get-ChildItem -Recurse -File | Sort-Object LastWriteTime -Descending | Select-Object -First 40`) and the open tickets under `.scratch/`.
- Changes scattered with no hot spot: widen the net.

Then dispatch one explorer subagent with a fresh context window (a `delegate` brief, role `explorer`) to walk the scoped area organically and report friction:

- Understanding one concept means bouncing between many small modules.
- **Shallow** modules: an interface nearly as complex as the implementation.
- Pure functions extracted for testability while the real bugs hide in how they are called (no **locality**).
- Tightly coupled modules leaking across their seams.
- Code that is untested, or hard to test through its current interface.
- Spike code (`prototypes/`) that production code has started importing.

Apply the **deletion test** to every suspect: would deleting it concentrate complexity, or just move it? "Concentrates" is the signal.

## 2. Report

Write one self-contained HTML file to the OS temp directory (`%TEMP%\architecture-review-<yyyyMMdd-HHmm>.html`), so nothing lands in the project. Open it with `start <path>` and give the user the absolute path. Follow [HTML-REPORT.md](HTML-REPORT.md) for the scaffold, diagram patterns, and tone.

Each candidate is a card: **Files**, **Problem** (one sentence), **Solution** (one sentence), **Wins** in locality and leverage terms, a **before/after diagram**, and a strength badge (`Strong`, `Worth exploring`, `Speculative`). Surface an ADR or `[DECIDED]` conflict only when the friction is real enough to reopen it, as a callout: "contradicts ADR-0007, worth reopening because…". End with one **Top recommendation**.

Propose no interfaces yet. Ask: "Which of these would you like to explore?"

## 3. Grill the pick

Call the Skill tool twice, for "grilling" and "domain-modeling", and walk the chosen candidate's design tree: constraints, dependency category, the shape of the deepened module, what sits behind the seam, which tests survive (replace, don't layer).

- Naming the deepened module after a concept not in the glossary: add the term.
- The user rejects the candidate for a load-bearing reason: offer an ADR, "so future surveys don't re-suggest it". Skip ephemeral reasons.
- Exploring alternative interfaces: use the design-it-twice pattern in `codebase-design`'s DESIGN-IT-TWICE.md.

Done when the user has picked a candidate and its grilling reached a decision (go, with the design, into `/to-spec` or `/implement`; or no, recorded as an ADR when the reason is load-bearing), or when the user declines every candidate.
