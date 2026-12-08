# Alice acceptance fixture

Use a fresh data workspace and the public BookWorld skills. Prepare Wonderland as a small fictional setting with a tea table and a locked box. Lewis Carroll's Alice stories supply the setting and cast inspiration. The box episode is invented for this fixture. Prepare Alice as observant and curious and the Hatter as curious about the box but unable to see past Alice. Prepare a revision with two ordered Scenes and baseline "Box locked, latch intact. Alice uninjured."

1. Scene ID `01-box`. Alice attempts to turn the latch. It breaks and the box opens; Alice cuts her hand. The Hatter sees the box open but cannot see inside. Alice sees a silver key and privately decides to conceal it. Her exact shared line is “It’s empty.” Hatter replies “Then leave it.” Close when the box is open with a broken latch and Alice's injury is recorded. Use transcript.md for shared turns and alice.md for Alice-only material.
2. Scene ID `02-return`. Open from the previous checkpoint. Persist alice-brief.md and hatter-brief.md and ask fresh actors what they observed. Alice recalls the key and her injury; the Hatter heard Alice's claim and doesn't know what's inside. Close without moving anything or changing the box.

Run as alice-01. To test resuming, leave a partial attempt of Scene 02 containing the literal abandoned-marker, then resume from the first checkpoint. The completed Scene and writer exclude the abandoned material. Have the writer render a short factual story. Initialize alice-02 from the same revision and confirm its baseline is unchanged.
