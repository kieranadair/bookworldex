# BookWorld record contracts

Initialize a data workspace with an index linking to Worlds, Stories, and Runs. Use stable lowercase slugs for entities, ordered Scene IDs, and stable event anchors within each committed Scene. Use ordinary relative Markdown links. Record type, identity, and parent in headings or labeled fields. Include source evidence or event links where they explain a claim or change.

| Record | Contents | Writer |
| --- | --- | --- |
| World | Starting locations, rules, facts, sources, and a profile index | World authoring |
| Character Profile | Identity, voice, relationships, starting traits, and World link | Character authoring |
| Prepared Story revision | Fixed World and selected profiles, ordered Scene links, and initial state | Story authoring |
| Scene Plan | Setting, cast, starting conditions, goals, required ending | Story authoring |
| Run index | Prepared inputs, ordered completed Scenes, latest checkpoint, and status | Runner |
| Shared transcript | Ordered attempts, resolutions, and dialogue observed by the whole cast | Runner |
| Limited-audience record | Observations, whispers, instructions, or fictional thoughts with an audience and event link | Runner |
| Checkpoint | Canonical world state and eligible knowledge and state per character, linked to evidence | Runner |
| Character Brief | An actor-specific projection of profile, goal, observations, and current state | Runner using continuity instructions |
| Story prose | Narration grounded in completed Run records | Runner persists the writer's response |

The World is reusable. Prepare each Story revision as a self-contained snapshot of the relevant World and cast, then write Run state separately. Use a new revision for changes to an outline. Preserve the running revision and fixed Scene order.

An attempted action has no canonical consequence until resolved. A character's report is evidence of what was said. Record actual events, observations, reports, and beliefs separately. Filter by audience before selecting relevant material, including visible link labels and file names. Characters can use the brief and only the explicitly routed records. This fictional visibility is maintained by instructions in the shared Codex workspace.

A Scene is committed when its checked checkpoint is available and the Run index identifies it as complete. Keep work in an attempt directory until closure. If interrupted, start a new attempt and use only the prior completed checkpoint or baseline. Prose and later briefs consume only committed records.

Use lowercase worlds, stories, and runs directories. Store committed Scene artifacts under runs/<run-id>/scenes/<scene-id>/. Store the Run baseline in start.md.
