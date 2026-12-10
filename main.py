"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes one single-line joke about a phone dying at 1% battery to
/output/entry.txt. Zero dependencies.
"""

import os

JOKE = (
    'At 1% my maps said "recalculating" and died, so legally '
    "I live at this roundabout now."
)


def main() -> None:
    # Gate guard: fail loudly rather than emit an invalid entry.
    assert 1 <= len(JOKE) <= 140, "entry must be 1-140 characters"
    assert len(JOKE.encode("utf-8")) <= 140, "entry must fit 140 bytes"
    assert "\n" not in JOKE and JOKE.strip(), "entry must be one real line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
