# BookWorld for Codex

Open this directory as a Codex project. Use these skills from its root:

1. `$bookworld-init` to scaffold a data workspace.
2. `$bookworld-world` to prepare a World.
3. `$bookworld-character` to establish its cast.
4. `$bookworld-story` to prepare a fixed Story revision.
5. `$bookworld-run` to play the Story or resume a Run. The runner invokes the writer after the final Scene.

A World can support several Stories and a prepared Story can support several independent Runs. The delivered artifact of a completed Run is its prose. Its Markdown records support role handoffs and continuity.

For a small acceptance run, ask Codex to follow [the Alice fixture](fixtures/alice.md) in a fresh workspace. Verify its artifacts with `python3 tests/check-workflow.py <data-workspace>`.
