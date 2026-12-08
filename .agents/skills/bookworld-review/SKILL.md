---
name: bookworld-review
description: Independently inspect a BookWorld Run for causal continuity, knowledge leaks, and errors in checkpoints or the resulting prose.
---

# Review a BookWorld Run

1. Identify the Run index and prepared Story revision. After the runner and writer stop, start a fresh read-only review task. Select `bookworld_reviewer` where custom agents are available. Otherwise start a generic subagent with the [reviewer instructions](../../../.codex/agents/bookworld-reviewer.toml). Give it the paths and what was requested of the Run. Omit prior agent conclusions and any fixture checker verdict. For a second-Run isolation claim, include both Run indexes and baseline records.
2. Ask the reviewer to inspect the artifacts and return a verdict with paths and evidence. Keep its access scoped to those artifacts and the prepared input. Do not route review findings back into an active or completed Run. Report findings to the user. A later fix is a separate change or replay.
3. Report the review verdict separately from any deterministic checks. Preserve `inconclusive` if the artifacts cannot establish the outcome. If a fresh reviewer is unavailable, report independent review as unverified.
