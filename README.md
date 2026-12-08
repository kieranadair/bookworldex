# BookWorld for Codex

## Codex Browser

Open or clone this repository in a Codex Browser session. From the repository root, ask:

> Follow the Codex Browser workflow in AGENTS.md. Run fixtures/alice.md from scratch in alice-browser-check and report the artifact check.

The current session runs the workflow using the repository's instructions and its available subagents. Python handles scaffolding and artifact checks.

For a guided example, send `/bookworld-walkthrough` as a Browser chat message. If the command picker intercepts it, ask “Follow the BookWorld walkthrough in AGENTS.md.” In a runtime with native skills, invoke `$bookworld-walkthrough`. The walkthrough uses the bundled Alice revision and reports an independent review alongside the artifact checker.

## Develop and test in the same session

Use the [reusable test workspace](testbed/README.md) to iterate on the skills and agents in this checkout. It seeds a prepared Alice Story and keeps generated runs separate from the tracked baseline.

## Native Codex skills

In a Codex runtime that exposes project-local skills, use these skills from the repository root:

1. `$bookworld-init` to scaffold a data workspace.
2. `$bookworld-world` to prepare a World.
3. `$bookworld-character` to establish its cast.
4. `$bookworld-story` to prepare a fixed Story revision.
5. `$bookworld-run` to play the Story or resume a Run. The runner invokes the writer after the final Scene.

A World can support several Stories and a prepared Story can support several independent Runs. The delivered artifact of a completed Run is its prose. Its Markdown records support role handoffs and continuity.

For a small acceptance run, ask Codex to follow [the Alice fixture](fixtures/alice.md) in a fresh workspace. Verify its artifacts with `python3 tests/check-workflow.py <data-workspace>`.
