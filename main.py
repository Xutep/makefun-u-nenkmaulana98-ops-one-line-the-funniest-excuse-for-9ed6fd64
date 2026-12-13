"""One line: the funniest excuse for being late.

Deterministic, standard library only. Writes exactly one line of
text to /output/entry.txt, as the competition gate requires
(UTF-8, 1 to 200 characters, a single excuse).
"""

import os

EXCUSE = (
    "I was ready on time, but my reflection blinked first "
    "and I had to win the rematch."
)


def output_path() -> str:
    # The grader mounts /output; a local process-driver grade instead
    # names its output folder in MAKEFUN_OUTPUT_DIR.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200
    assert "\n" not in EXCUSE
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
