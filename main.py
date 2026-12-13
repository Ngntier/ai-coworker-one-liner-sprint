"""One line about the colleague who never sleeps, only reboots."""

import os
from pathlib import Path

STANDUP = (
    "My AI coworker never calls in sick; it just hallucinates "
    "through standup and we minute it as 'vision'."
)


# Attendance: perfect. Accuracy: a matter of corporate interpretation.
def deliver() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(STANDUP, encoding="utf-8")


if __name__ == "__main__":
    deliver()
