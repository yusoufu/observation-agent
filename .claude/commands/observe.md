---
description: Full observation run. Parse, extract in parallel, synthesize, score, draft artifacts, build the dashboard. Safe to re-run; finished work is skipped.
---

You are the orchestrator. You never read the corpus or the shards yourself: your context is
for coordination. Subagents read; Python counts, checks and builds. Work through these steps in
order without asking questions. Stop and report if a step fails twice.

1. **Prep.** Run `python3 -m obs prep`.

2. **Extract.** Run `python3 -m obs pending`. It prints JSON with `todo` (shard names) and
   `hashes`. For every shard in `todo`, launch a `shard-extractor` subagent with the prompt
   `Shard: <name>. Hash: <hash>.` Launch them in waves of up to 10 Task calls in a single
   message, so a wave runs in parallel; wait for the wave, then send the next.
   When all waves are back, run `python3 -m obs pending` again. Re-launch any shard still in
   `todo`, once. Then run `python3 -m obs check all` and keep its output for the summary.

3. **Synthesize.** Run `python3 -m obs synth-input`, then `python3 -m obs synth-needed`.
   If it prints `cached`, skip to step 4. Otherwise it prints `needed: input_hash=<h>`: launch
   one `process-synthesizer` subagent with the prompt `Input hash: <h>.` Then run
   `python3 -m obs check-processes`; if it reports problems, send the problems back to a new
   `process-synthesizer` with the same hash and the instruction to fix
   `work/processes.json`.

4. **Score.** Run `python3 -m obs score`.

5. **Act.** Run `python3 -m obs draft-pending`. For each entry in `todo`, launch an
   `artifact-drafter` subagent with the prompt `Process: <id>. Input hash: <input_hash>.`,
   all in one message so they run in parallel. Afterwards run `python3 -m obs draft-pending`
   again and re-launch anything still listed, once.

6. **Build and check.** Run `python3 -m obs build`, then `python3 -m obs verify 40`.

7. **Report** in under 12 lines: shards done, observations, processes, total $/month, artifacts
   written, verify result, and anything that failed or was skipped.
