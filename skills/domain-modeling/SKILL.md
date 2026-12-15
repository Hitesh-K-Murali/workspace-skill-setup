---
name: domain-modeling
description: Build and sharpen the project's domain language. Use when a term is fuzzy or overloaded, or when editing GLOSSARY.md or an ADR.
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/domain-modeling
---

# Domain Modeling

Actively build and sharpen the project's domain model as you design: challenge terms, invent edge-case scenarios, and write the glossary and decisions down the moment they crystallise. (Merely *reading* `GLOSSARY.md` for vocabulary is not this skill; any skill does that in one line. This skill is for *changing* the model.)

## File structure

Most projects have a single context: `GLOSSARY.md` at the project root and `docs/adr/NNNN-slug.md` beside it. If a `GLOSSARY-MAP.md` exists at the root, the project has several contexts; follow the map to the right `GLOSSARY.md`. See [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md).

Create files lazily: only when you have something to write.

If the project's living design doc already has a glossary section, that section **is** the glossary: sharpen it in place rather than starting a second `GLOSSARY.md`, and say so to the user once.

## During the session

- **Challenge against the glossary.** When the user uses a term that conflicts with the glossary, call it out immediately: "Your glossary defines 'mailbox' as X, but you seem to mean Y. Which is it?"
- **Sharpen fuzzy language.** When a term is vague or overloaded, propose one canonical term: "You're saying 'node': the Host device, or any paired device? Those are different things."
- **Discuss concrete scenarios.** Stress-test relationships with specific scenarios that probe the edges and force precision about where one concept ends and the next begins.
- **Cross-reference with code.** When the user states how something works, check whether the code agrees. Surface contradictions: "Your server deletes the staged file before the hash check, but you just said deletion waits for verification. Which is right?"
- **Update the glossary inline.** When a term is resolved, write it right then; never batch. The glossary holds definitions only: no implementation details, no specs, no scratch notes.

## ADRs, sparingly

Offer an ADR only when all three are true:

1. **Hard to reverse**: changing your mind later costs something real.
2. **Surprising without context**: a future reader will wonder "why did they do it this way?"
3. **The result of a real trade-off**: there were genuine alternatives and one was picked for reasons.

If any is missing, skip the ADR. Format: [ADR-FORMAT.md](./ADR-FORMAT.md).

When the project has a living design doc with a decision log, an ADR-worthy decision gets both: the ADR holds the *why*, and the design doc's decision-log row points at the ADR (call the Skill tool with "design-doc" for the row format).
