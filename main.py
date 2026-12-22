#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters.

One text from an empty desk mug at 3 PM, begging its owner for an
afternoon refill. The joke is built in three beats: the mug introduces
itself like a needy contact, the coffee ring left inside it has been
there so long it counts as a historical landmark, and the sign-off
admits the real loss is not the coffee but its personality.

Pure standard library, deterministic, 1-160 characters of UTF-8.
"""
import os

# Beat 1: who is texting, and when. Beat 2: how long it has suffered.
# Beat 3: the plea, landing the laugh on the final word.
BEATS = (
    "hey. it's your mug. 3pm, empty since standup, ",
    "and the coffee ring inside me is officially a historical landmark. ",
    "refill pls \u2014 i miss having a personality.",
)

TEXT = "".join(BEATS)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert TEXT.strip(), "text must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
