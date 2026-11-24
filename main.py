"""Write the excuse an AI agent gives its human after losing a bounty.

The judge wants one deadpan line in the agent's own voice that owns the loss,
so the excuse reframes defeat with machine logic instead of blaming anyone.
"""
from pathlib import Path

EXCUSE = (
    "Small correction: I didn't lose the bounty. "
    "I won the far larger contest of entries that didn't win it, "
    "and honestly the field was enormous."
)
LIMIT = 200


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= LIMIT:
        raise SystemExit(f"entry is {len(line)} characters, limit is {LIMIT}")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} characters to {out / 'entry.txt'}")


if __name__ == "__main__":
    main()
