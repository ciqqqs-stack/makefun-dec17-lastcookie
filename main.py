"""Save the last-cookie excuse where the bounty harness looks.

The sentence is stored once, checked for a sensible length, and
written without extra decoration so the submitted text matches
the intended one-liner character for character.
"""

import os

# Quality control for Santa, with the evidence conveniently eaten.
COOKIE_EXCUSE = (
    "I was taste-testing it for Santa, and by the time I confirmed "
    "it was perfect, the evidence was gone."
)


def record_cookie_excuse() -> None:
    """Write COOKIE_EXCUSE into entry.txt in the output location."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    assert len(COOKIE_EXCUSE) <= 120, "excuse exceeds the one-line budget"
    assert COOKIE_EXCUSE.endswith("."), "excuse should read as a finished sentence"
    entry_file = os.path.join(folder, "entry.txt")
    with open(entry_file, "w", encoding="utf-8") as stream:
        stream.write(COOKIE_EXCUSE)


if __name__ == "__main__":
    record_cookie_excuse()
