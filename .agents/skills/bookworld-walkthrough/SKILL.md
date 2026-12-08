---
name: bookworld-walkthrough
description: Walk a new BookWorld user through the bundled two-scene Alice example in the local testbed.
---

# BookWorld walkthrough

Use this skill for `$bookworld-walkthrough` or the Browser prompt `/bookworld-walkthrough` routed by the project instructions. Work in the current project.

1. From the root, run `python3 scripts/testbed.py`. Use the prepared Alice revision at `testbed/active/stories/alice/r1/index.md`. Leave the tracked seed untouched. If an Alice example Run already exists, use it for an explanation-only walkthrough when requested. For a live rerun, run `python3 scripts/testbed.py --reset` to archive the active workspace and seed a clean one.
2. Open the [Alice fixture](../../../fixtures/alice.md). Briefly show the user where the World, profiles, and ordered Scene Plans live. Use the [run instructions](../bookworld-run/SKILL.md) and the Browser role-routing instructions in the [project guide](../../../AGENTS.md) to run the fixture from the prepared revision. Skip authoring, which is already represented by the seed. Exercise the scripted interruption and independent second Run when doing a live walkthrough.
3. Show one example of each handoff using files from the Run: an attempted action and world resolution, the shared transcript and a restricted observation, the checkpoint and the two next-Scene briefs, and the finished prose. Explain how the Hatter’s belief differs from what Alice saw.
4. On a live walkthrough, run `python3 tests/check-workflow.py testbed/active`, then invoke the [independent review](../bookworld-review/SKILL.md). Report the mechanical checker and the semantic review separately. Link to the actual Run and prose. On an explanation-only walkthrough, identify the existing artifacts used and whether their checks were rerun.

Use the available session tools throughout. If role subagents are unavailable, explain the prepared example and identify which live handoffs could not be tested.
