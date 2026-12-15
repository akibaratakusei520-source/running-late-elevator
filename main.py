"""Write the running-late excuse to /output/entry.txt."""

import os

# A small vivid scene instead of traffic or oversleeping.
LINE = (
    "Sorry I'm late — my elevator stopped between floors and the only "
    "other passenger insisted on finishing his story about a worse elevator."
)



def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
