"""Initialize the Markdown record workspace without overwriting existing records."""
import argparse
from pathlib import Path


def seed(path, content):
    try:
        with path.open("x", encoding="utf-8") as handle:
            handle.write(content)
    except FileExistsError:
        if not path.is_file():
            raise


def initialize(workspace):
    source = Path(__file__).resolve().parents[1] / "contracts"
    templates = workspace / "contracts" / "templates"
    templates.mkdir(parents=True, exist_ok=True)
    seed(workspace / "contracts" / "records.md", (source / "records.md").read_text())
    template_links = []
    for template in sorted((source / "templates").glob("*.md")):
        seed(templates / template.name, template.read_text())
        template_links.append(f"- [{template.stem}](contracts/templates/{template.name})")
    for name in ("worlds", "stories", "runs"):
        folder = workspace / name
        folder.mkdir(exist_ok=True)
        seed(folder / "index.md", f"# {name.title()}\n\n[Workspace](../index.md)\n")
    index = workspace / "index.md"
    seed(index, """# BookWorld workspace

- [Worlds](worlds/index.md)
- [Stories](stories/index.md)
- [Runs](runs/index.md)
- [Record contracts and ownership](contracts/records.md)

Prepare a World, then its Character Profiles, then a Story revision. Run the prepared revision.

## Templates

""" + "\n".join(template_links) + "\n")
    return index


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workspace", type=Path)
    print(initialize(parser.parse_args().workspace))
