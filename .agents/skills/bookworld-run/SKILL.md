---
name: bookworld-run
description: Start, execute, or resume a BookWorld Run from a prepared Story revision.
---

# BookWorld run

The main Codex instance is runner and owns record writes. Read the project contracts and the prepared Story revision. Accept a Run ID and optional resume or initialize-only instruction. On start, create a fresh directory at `runs/<run-id>/` and a `start.md` from the frozen baseline. Reject an existing Run ID unless resuming. Record the revision identity and ordered Scene IDs in the Run index. Initialize-only stops after persisting this starting state.

For each Scene in order:
1. Load the Scene Plan and last committed checkpoint or baseline. Create an attempt directory. Use the continuity skill to compile opening briefs; save them in the attempt. The director selects the next actor. Use a fresh BookWorld actor task and pass the brief and eligible updates directly. Give fixture actors their prescribed lines where applicable. Avoid passing the parent conversation.
2. Ask for dialogue, a physical attempt, or fictional thought. World resolution determines consequences of physical attempts using the World, current state, and plan. Record attempts and outcomes in order before the next turn. Put shared observations and dialogue in transcript.md; put restricted material in separate files with audience and event links. Route the visible result to the next actor. Preserve spoken claims as reports.
3. The director can introduce plausible changes in circumstances if a Required Beat is threatened. Check the required ending against the record; persist canonical state and actor-specific observations in checkpoint.md when satisfied. Publish the attempt as `scenes/<scene-id>/` within the Run and update the Run index. Use the checkpoint template linked from the workspace index. Keep an interrupted attempt outside the completed set. On resume choose the first incomplete Scene and rebuild from the last completed checkpoint; if it still cannot close after one retry, record `Status: blocked`, `Blocked Scene: <scene-id>`, and `Unmet condition: <required ending>` in the Run index, then report the same information to the author and stop. Leave the latest completed checkpoint intact. Keep the failed attempts outside the committed Scene list and skip the writer. If a complete Scene directory exists after interruption but was never indexed, validate its checkpoint before completing the index update.
4. When all Scenes are committed, mark the Run complete and use the writer skill to produce prose.

Keep actor read scope explicit, including during later turns. The runner can perform directing and world resolution, or delegate bounded calls when their context warrants it.
