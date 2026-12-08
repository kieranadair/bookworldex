# BookWorld

Read [the record contracts](contracts/records.md) before creating or routing story records. The main Codex instance owns Run writes. Character tasks receive only the material routed to their role.


For the prompt `/bookworld-walkthrough`, follow the [walkthrough instructions](.agents/skills/bookworld-walkthrough/SKILL.md) directly. Treat the slash text as a chat request when the Browser command picker has no matching entry.

## Codex Browser workflow

When this session lacks the BookWorld skill catalog or named-agent selector, run the workflow in the current session. Read the relevant skill files directly as instructions. Keep a single Codex orchestrator throughout.

1. Initialize from the repository root with `python3 scripts/init-workspace.py <data-workspace>`. Follow the [initialization instructions](.agents/skills/bookworld-init/SKILL.md).
2. Prepare the [World](.agents/skills/bookworld-world/SKILL.md), [Character Profiles](.agents/skills/bookworld-character/SKILL.md), and [Story revision](.agents/skills/bookworld-story/SKILL.md) in that order.
3. Follow the [Run](.agents/skills/bookworld-run/SKILL.md) and [continuity](.agents/skills/bookworld-continuity/SKILL.md) instructions in this session. Use a generic subagent for each fresh actor task, providing the [actor instructions](.codex/agents/bookworld-actor.toml) and only the role's brief and eligible observations. Use the [writing workflow](.agents/skills/bookworld-write/SKILL.md) and give a fresh generic writer the [writer instructions](.codex/agents/bookworld-writer.toml) and completed records.
4. For the [Alice acceptance fixture](fixtures/alice.md), start with a fresh data workspace and prepare the inputs there. Run `python3 tests/check-workflow.py <data-workspace>` from the repository root. Report the checker result and how the roles were invoked.

The browser workflow does not start a nested Codex CLI or app server. Use native skills and named agents when the current runtime exposes them. If the current session lacks subagents, report that limitation before claiming a role-handoff check.
