"""The alarm clock pleads its case: snooze was a promotion."""

import os
from pathlib import Path

DEFENSE = (
    "I did ring \u2014 you negotiated, hit snooze, and promoted me "
    "to 'later,' so I respected the new management."
)


def resolve_target() -> Path:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    return out / "entry.txt"


def speak() -> None:
    path = resolve_target()
    path.write_text(DEFENSE + "\n", encoding="utf-8")
    print(f"alarm defense ({len(DEFENSE)} chars) at {path}")


if __name__ == "__main__":
    speak()
