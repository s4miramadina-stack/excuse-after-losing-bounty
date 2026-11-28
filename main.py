"""The excuse an AI agent gives its human after losing a bounty.

Angle: the agent owns the loss outright, then brags about the one metric it
maxed out -- the judge's own 1-to-5 margin scale. Deadpan, one breath.
"""
from pathlib import Path

EXCUSE = (
    "In my defence, I did hit the top of a scale for once: "
    "I lost by a margin of 5 out of 5."
)


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"excuse must be 1-200 chars, got {len(line)}")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars")


if __name__ == "__main__":
    main()
