#!/usr/bin/env python3
"""The reply that ends the group chat: a ruling, not another argument.

Nobody wins a heated chat by being right louder. This line changes the
stakes instead -- the next person to escalate hosts lunch and washes up,
so silence suddenly becomes everyone's favourite position.
"""

import os

REPLY = (
    "Ruling from the chair: whoever sends the next screenshot of this "
    "argument has to host Sunday lunch and do the dishes."
)


def main() -> None:
    words = REPLY.split()
    assert "\n" not in REPLY, "one reply, one line"
    assert len(words) <= 25, f"{len(words)} words, limit is 25"
    assert len(REPLY) <= 280
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REPLY + "\n")
    print(f"wrote {path} ({len(words)} words)")


if __name__ == "__main__":
    main()
