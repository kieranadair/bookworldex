# BookWorld test workspace

Use this directory while developing and testing the project in the current Codex session. The same skills and role definitions serve both this workspace and other stories.

- [alice/](alice/) holds the tracked Wonderland baseline, profiles, and prepared Story revision. Edit these to change the seed for later tests. Update the frozen revision snapshot explicitly if a change should affect that revision.
- `active/` holds the editable test workspace and its generated run artifacts. Keep experimental changes here until they are worth copying back to the seed.
- `archive/` retains prior active workspaces so test evidence and experiments survive a reset. Active and archived workspaces are local and ignored by Git.

Use `/bookworld-walkthrough` in Browser for a guided run from the seed. Keep World and character research in the tracked [Alice seed](alice/), linked from the relevant World or profile indexes. Keep run artifacts and exploratory edits in the active workspace.

Run `python3 scripts/testbed.py` from the project root to create or reuse the active workspace. Run `python3 scripts/testbed.py --reset` to archive the active workspace and open a clean copy of the baseline. Work stays in the current checkout.

To test the runtime, ask Codex to follow the Browser workflow and run the Scene execution portion of [the Alice fixture](../fixtures/alice.md) against the prepared [Alice revision](alice/stories/alice/r1/index.md) copied into `testbed/active/`. Use that workspace's revision and fresh `alice-01` and `alice-02` Run IDs after a reset. Then run `python3 tests/check-workflow.py testbed/active`. Use the fixture's from-scratch instructions when testing authoring itself.
