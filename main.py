"""The Printer's Defence: one line, in the printer's own voice."""

import os

ENTRY = "I jammed because you pressed Print 14 times — I thought panic was a team activity."
FALLBACK = "I jammed in self-defence: nobody warned me the deadline was a team sport."
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line if it passes the gate, else the fallback."""
    cleaned = " ".join(line.split())
    if not (MIN_CHARS <= len(cleaned) <= MAX_CHARS):
        return FALLBACK
    if "http" in cleaned or "www." in cleaned:
        return FALLBACK
    return cleaned


def main() -> None:
    line = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(output_dir):
        try:
            os.makedirs(output_dir, exist_ok=True)
        except OSError:
            output_dir = "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)


if __name__ == "__main__":
    main()
