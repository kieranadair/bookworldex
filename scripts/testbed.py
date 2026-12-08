"""Prepare or reset the reusable BookWorld Alice test workspace."""
import argparse
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

PROJECT = Path(__file__).resolve().parents[1]
TESTBED = PROJECT / "testbed"
ACTIVE = TESTBED / "active"


def prepare(reset):
    if ACTIVE.is_symlink() or (ACTIVE.exists() and not ACTIVE.is_dir()):
        raise SystemExit(f"Expected a directory at {ACTIVE}")
    if ACTIVE.exists() and not reset:
        return ACTIVE

    with TemporaryDirectory(prefix=".setup-", dir=TESTBED) as staging:
        new = Path(staging) / "workspace"
        subprocess.run(
            [sys.executable, str(PROJECT / "scripts/init-workspace.py"), str(new)],
            check=True,
            stdout=subprocess.DEVNULL,
        )
        for branch in ("worlds", "stories"):
            shutil.copytree(TESTBED / "alice" / branch, new / branch, dirs_exist_ok=True)

        archived = None
        if ACTIVE.exists():
            archive = TESTBED / "archive"
            archive.mkdir(exist_ok=True)
            stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
            archived = archive / f"alice-{stamp}"
            ACTIVE.rename(archived)
        try:
            new.rename(ACTIVE)
        except OSError:
            if archived is not None and not ACTIVE.exists():
                archived.rename(ACTIVE)
            raise

    if archived is not None:
        print(f"Archived previous workspace: {archived.relative_to(PROJECT)}")
    return ACTIVE


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reset", action="store_true", help="Archive active and install a clean baseline.")
    print(prepare(parser.parse_args().reset).relative_to(PROJECT))
