"""One line, in the voice of the bag that took the damage.

The grievance is mechanical, not sentimental: curbs taken by the
telescopic handle, a spinner wheel locked sideways for the whole
drag home, and the owner blaming the steering afterwards.
"""

import os

SPOKEN_BY_THE_BAG = (
    "You hauled me up every curb by my handle, dragged me home "
    "with one wheel sideways and screaming, then called me "
    "'hard to steer.'"
)


def deliver() -> None:
    target_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    destination = os.path.join(target_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(SPOKEN_BY_THE_BAG)


if __name__ == "__main__":
    deliver()
