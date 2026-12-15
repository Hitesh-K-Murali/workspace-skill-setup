---
name: tdd
description: Test-first red-green loop at agreed seams. Use when building a feature or fixing a bug test-first, or the user mentions TDD or red-green.
metadata:
  upstream: mattpocock/skills@4ae2317 skills/engineering/tdd
---

# Test-Driven Development

TDD is the red → green loop. This skill is the reference that makes the loop produce tests worth keeping: what a good test is, where tests go, the anti-patterns, and the rules of the loop. Consult every section before and during the loop, not after.

Read `GLOSSARY.md` (if it exists) so test names match the domain language, and respect ADRs in the area. Read `docs/agents/workflow.md` for the test commands.

## What a good test is

Tests verify behaviour through public interfaces, not implementation details. Code can change entirely; tests shouldn't. A good test reads like a specification ("a photo is deleted from the phone only after the laptop verified its hash") and survives refactors because it doesn't care about internal structure. See [tests.md](tests.md) for examples (TypeScript and Python) and [mocking.md](mocking.md) for when to mock.

## Seams: where tests go

A **seam** is the public boundary you test at. Tests live at seams, never against internals.

**Test only at agreed seams.** A seam named in the spec or ticket is already agreed. With no spec, write down the seams under test and confirm them with the user before writing any test, each with a one-line note on what it catches and what it misses.

When the shape of the interface is itself in question, call the Skill tool with "codebase-design" for the vocabulary (module, interface, depth, seam, adapter). It is a reference to consult, not a session to run.

## Anti-patterns

- **Implementation-coupled**: mocks internal collaborators, tests private functions, or verifies through a side channel (reading the database or the disk instead of using the interface). The tell: it breaks on a refactor that changed no behaviour.
- **Tautological**: the expected value is recomputed the way the code computes it, so it passes by construction. Expected values come from an independent source: a known literal, a worked example, the spec, a test vector.
- **Horizontal slicing**: all tests first, then all code. Work in **vertical slices**: one test, one implementation, repeat, each test a **tracer bullet** that responds to what the last cycle taught you.

## Rules of the loop

- **Red before green.** Write the failing test, **run it, and see it fail for the reason you expect** (an import error is not the red you want). Then write only enough code to pass it.
- **One slice at a time.** One seam, one test, one minimal implementation per cycle.
- **Refactoring is not part of the loop.** It belongs to review (`two-axis-review`), with the tests green throughout.
