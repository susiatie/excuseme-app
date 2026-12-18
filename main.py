"""ExcuseMe: an App Store description written to /output/entry.txt.

Boss Mode is not responsible for the goose.
"""

from pathlib import Path

DESCRIPTION = (
    "Late? Again? Meet ExcuseMe — the excuse generator trusted by 40,000 "
    "chronically late professionals. Pick your situation (traffic, cat, "
    "mysterious goose), choose your tone from 'sincerely sorry' to "
    "'legally distinct from lying', and get a send-ready text in 3 seconds. "
    "New: Boss Mode learns your manager's name, your commute, and exactly "
    "how many times you've blamed the train this month. Download free. "
    "Arrive late, land softly."
)


def publish():
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(DESCRIPTION, encoding="utf-8")


if __name__ == "__main__":
    publish()
