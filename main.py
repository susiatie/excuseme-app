"""ExcuseMe App Store description, written to /output/entry.txt.

Boss Mode is not responsible for the goose.
The goose, however, has excellent references.
"""

from pathlib import Path

DESCRIPTION = (
    "ExcuseMe writes the perfect excuse in 10 seconds: pick late, sick, "
    "or stuck in traffic, choose your tone from professional to "
    "unhinged, and send. Trusted by 40,000 professionals who were "
    "definitely on their way. New: Boss Mode adds a calendar invite "
    "and a goose."
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(DESCRIPTION, encoding="utf-8")


if __name__ == "__main__":
    main()
