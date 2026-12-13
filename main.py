import os
from pathlib import Path

LINE = "My AI coworker does the work in 4 seconds, then I spend an hour making it look like I suffered for it."


# The suffering is artisanal; the delivery is automated.
def deliver() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    deliver()
