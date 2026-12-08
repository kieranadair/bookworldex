"""Check artifacts from the public Alice acceptance workflow."""
import argparse
from pathlib import Path


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def main(root):
    run = root / "runs" / "alice-01"
    first = run / "scenes" / "01-box"
    second = run / "scenes" / "02-return"
    check((root / "index.md").is_file(), "Missing workspace index")

    transcript = (first / "transcript.md").read_text()
    dialogue = ("It’s empty.", "Then leave it.")
    sequence = ["attempts", "latch breaks", *dialogue]
    positions = [transcript.find(item) for item in sequence]
    check(min(positions) >= 0 and positions == sorted(positions),
          "Expected an ordered attempt, resolution, and two lines of dialogue")
    check("silver key" not in transcript.lower(), "The shared transcript revealed the key")
    check("silver key" in (first / "alice.md").read_text().lower(), "Missing Alice's observation")

    alice = (second / "alice-brief.md").read_text().lower()
    hatter = (second / "hatter-brief.md").read_text().lower()
    check(all(item in alice for item in ("silver key", "cut", "broken")), "Alice lost continuity")
    check("broken" in hatter and "claim" in hatter, "The Hatter lost continuity")
    check("silver key" not in hatter and "alice.md" not in hatter, "The Hatter learned a private fact")

    story = (run / "story.md").read_text()
    check("silver key" in story.lower() and all(line in story for line in dialogue),
          "The writer lost private knowledge or exact dialogue")
    check(all("abandoned-marker" not in text for text in (alice, hatter, story)),
          "Abandoned material leaked into the resumed Scene or prose")

    fresh = (root / "runs" / "alice-02" / "start.md").read_text().lower()
    check("box locked, latch intact" in fresh and "alice uninjured" in fresh,
          "The second Run diverged from the prepared baseline")
    print("Standalone Alice workflow artifacts passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    main(parser.parse_args().workspace)
