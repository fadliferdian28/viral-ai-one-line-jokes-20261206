"""Viral AI One-Line Jokes — a make.fun program/v1 entry.

The gag works by letting the machine stall on its own job: asked for a
joke, the AI agrees cheerfully and then treats laughing as something it
needs clearance for, as if finding a joke funny were a policy question
to look up in its training data first. The setup promises a punchline;
the punchline is that the punchline needs permission — the machine is
so careful about the rules that it polices its own sense of humour.
"""

import os
from pathlib import Path

ENTRY = (
    "I asked an AI for a joke, and it said, 'Sure — but first let me "
    "check my training data to see if I'm allowed to find it funny.'"
)


def main() -> None:
    """Write the joke to entry.txt inside the make.fun output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    data = (ENTRY + "\n").encode("utf-8")
    target.write_bytes(data)
    if target.read_bytes() != data:
        raise RuntimeError("entry.txt does not match the joke")


if __name__ == "__main__":
    main()
