---
name: verify-gate
description: Evidence gate before calling work done (each claim run at its level, E0 to E5, and recorded). Use before saying something works, or when asked to test, validate, or prove it.
---

# Verify gate

**Done** means every claim has evidence at the level it needs. This skill is stage 6 of `C:/Users/hibub/workspace/_kit/protocols/lifecycle.md`. Its leading idea is the **evidence ladder**: a claim is only as strong as the highest rung it has actually been run at.

## The evidence ladder

| Level | Evidence | Proves | Typical command |
|---|---|---|---|
| **E0** | Claim only: code written, "should work" | nothing | none |
| **E1** | Static: types, lint, build | it is well-formed | the check command |
| **E2** | Test at an agreed seam, **seen red, then green** | the logic does what the test says | one test file |
| **E3** | End to end: the real process runs and you observe the behaviour | it works as a user or caller meets it | run command, `curl`, CLI with a fixture, the browser preview |
| **E4** | Measured: numbers under stated conditions against a threshold | it is fast, small, or reliable enough | timing harness, repeated runs, p50/p95 |
| **E5** | Field: the real device, network, or person | it survives reality | a HITL script the user runs |

A level is reached only by running it in this session, or by a run you can point at (a CI job, a test log with a timestamp). Reading code is not a rung.

## Steps

1. **List the claims.** Every acceptance criterion on the ticket, every Verification Plan row the ticket covers, plus every claim you are about to make in your summary ("handles resume", "no data leaves the phone unencrypted").

2. **Assign the required level.** Use the ticket or spec. Without one: E2 for pure logic, E3 for anything run by a user or another process, E4 for every `[MEASURE]` claim, E5 where only the real device or network can show it.

3. **Run the strongest evidence you can reach**, highest required first. Capture the exact command and the lines of output that carry the signal. **Redact secrets** (tokens, pairing secrets, keys) as `<REDACTED>`.
   - **Seen red.** A test that has never failed proves nothing. For any new test, confirm it fails without the change: stash the change, or mutate the code, and confirm with a diff that the mutation landed.
   - **E3 in this harness**: start the project's dev server by name with `preview_start` (from `.claude/launch.json`), drive it with the browser tools, read console and network for errors. For a CLI or server, run it and `curl` it. Use the scratchpad directory for throwaway data, never the project's real data folders.
   - **E4**: state the conditions (device, network, payload size, run count) and report the distribution, not one lucky run.
   - **E5**: write a HITL script (call the Skill tool with "diagnose" and copy its `scripts/hitl-loop.template.ps1` or `.sh`) so the human's steps are structured and their observations come back as `KEY=VALUE`.

4. **Record** on the ticket under `## Evidence` (or in the reply when there is no ticket):

   ```
   | Criterion | Required | Reached | Command | Result |
   |---|---|---|---|---|
   | Photo restored byte-identical | E3 | E3 | `curl ... | sha256sum` | hashes match: 3/3 photos |
   | Upload p95 < 8 s on LTE | E4 | UNVERIFIED | needs the phone on mobile data | HITL script: prototypes/relay/hitl-upload.ps1 |
   ```

5. **Report honestly.** Below its required level, a row is **UNVERIFIED**: say why, and what exact step would verify it. Never round up: "tests pass" when only the check command ran is a false report.

## Done

Done when every claim from step 1 has a row, every row is either at its required level or marked UNVERIFIED with the next step, and the summary to the user uses the same words as the table.
