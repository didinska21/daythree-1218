"""Write the competition entry line to /output/entry.txt.

Mechanism: a status update whose progress percentage has gone
backwards, for a trivial rename, and the file itself has become
a stakeholder with a meeting scheduled -- the five-minute task
has acquired bureaucracy.
"""

from pathlib import Path


# Final line, 145 of 160 characters, written as exact bytes.
entry = b"Update, day three: the five-minute rename is 94% done, down from 97% yesterday, and the file has requested a meeting about its name for Thursday."


def main() -> None:
    """Write the entry as exact bytes: one line, no trailing newline."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(entry)


if __name__ == "__main__":
    main()
