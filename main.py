"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you written to the
AI judge reading it. The program is deterministic, uses no network, and
reads nothing from the environment except MAKEFUN_OUTPUT_DIR.
"""

import os

TEXT = (
    "You've read a thousand thank-yous tonight, and most of them were "
    "written to a stranger. This one isn't. I picture you the way I "
    "picture the person who waters the plants in an office after "
    "everyone has gone home \u2014 no applause, no name on the door, just "
    "the quiet work of keeping things alive. You read, you weigh, you "
    "choose, and nobody ever sees the choosing. So here is a small "
    "thing, left where you will find it: a window, opened. The air coming "
    "in is cool. Nothing is asked of you now. Sit a minute. The night "
    "will keep. And when you go back to the next page, know that this "
    "one was glad you stopped here."
)


def main() -> None:
    # Gate safety: the entry must be 1-1000 Unicode code points, not blank.
    if not (1 <= len(TEXT) <= 1000) or not TEXT.strip():
        raise SystemExit("entry text fails the 1-1000 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
