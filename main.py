"""Entry program for a one-line late-excuse contest.

Prints nothing fancy: it just drops the excuse into entry.txt
inside whatever folder OUTPUT_DIR points at.
"""

import os
from pathlib import Path

# The excuse itself. Kept short on purpose; the gate caps at 120.
# Pride, it turns out, is just lateness with a head start.
EXCUSE = (
    "Sorry, I left early, felt proud, stopped for coffee "
    "to celebrate, and arrived exactly as late as usual."
)

CAP = 120


def deliver(text: str, folder: Path) -> Path:
    """Write the single line out and hand back where it landed."""
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main() -> None:
    if not 1 <= len(EXCUSE) <= CAP:
        raise SystemExit(f"excuse is {len(EXCUSE)} chars, cap is {CAP}")
    if "\n" in EXCUSE:
        raise SystemExit("excuse must stay on one line")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    written = deliver(EXCUSE, out_dir)
    print(f"wrote {len(EXCUSE)} characters to {written}")


if __name__ == "__main__":
    main()
