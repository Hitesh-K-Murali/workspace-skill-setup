# Measure spike

A runnable **harness** that puts a number on a claim, under stated conditions, against a **threshold** agreed before the first run. Use it for every `[MEASURE]` tag, and for any question that real hardware or a real network answers better than reasoning: hole-punch success rates, upload throughput on mobile data, background-task survival on a phone, disk or memory cost per thousand items.

If the question is about how something should behave or look, this is the wrong branch: use [LOGIC.md](LOGIC.md) or [UI.md](UI.md).

## Process

### 1. Pin the claim

Write three lines at the top of the README before writing code:

- **Claim**: the sentence from the design doc, with its section (`§9.3: the laptop's outbound connection survives NAT rebinding`).
- **Threshold**: the number that decides it (`≥ 95% of 50 reconnects within 10 s`). If nobody has a threshold, stop: that is an `[OPEN]` decision for the user, not a measurement.
- **Conditions**: what is held fixed (device models, OS versions, network type, payload size, run count) and what varies.

### 2. Build the smallest harness that exercises the real path

Measure the real thing, not a model of it: the actual library, the actual device, the actual network. Fake only what the claim does not cover. Standard-library code and one file are best; the harness is throwaway.

Make every run produce one machine-readable line (JSON or CSV), so results append to a file and are never copied by hand.

### 3. Run enough times to see the distribution

One lucky run proves nothing. Repeat (often 20 to 50 times, more for rare failures), and report p50, p95, worst, and the failure count. Record the conditions of each batch. When a human must act (switching networks, locking the phone), drive them with a HITL script: call the Skill tool with "diagnose" for the template.

### 4. Write the results table

```
| Conditions | Runs | p50 | p95 | Worst | Failures | Threshold | Verdict |
|---|---|---|---|---|---|---|---|
| iPhone 13, LTE, 5 MB JPEG | 30 | 3.1 s | 6.8 s | 9.4 s | 0 | p95 < 8 s | pass |
```

### 5. Verdict and write-back

**Pass**, **fail**, or **inconclusive** (and what would settle it). Write it back per the [SKILL](SKILL.md): the design-doc tag moves from `[MEASURE]` to `[PROPOSED]` (the owner promotes it to `[DECIDED]`) or to `[OPEN]` on a fail, with a decision-log row pointing at this README.

## Anti-patterns

- **Moving the threshold after seeing the numbers.** Record the original threshold and the result; propose a new threshold as a separate decision.
- **Measuring on the dev machine's loopback** when the claim is about a phone on mobile data. Name the gap as a condition, or don't call it a verdict.
- **Averages without tails.** Users feel p95 and the worst case.
