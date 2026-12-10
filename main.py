"""Write the letter a friend needs after their first crypto mistake.

A tiny program for make.fun's program/v1 harness: it writes one short,
warm letter to /output/entry.txt. The letter opens on the exact
coin-and-dollar detail of the mistake, names how it feels, passes on a
single honest lesson, and closes with a one-line rule the friend can
keep. It is plain spoken on purpose -- warmth beats cleverness here.

The letter is fixed text, so every run writes the same bytes: no clock,
no randomness, no network. The gate wants 1 to 700 characters of UTF-8
text; this letter is 696 characters.
"""

import os
import stat

LETTER = """Hey,

I heard about the $340 \u2014 the coin you'd never heard of, bought at 2 a.m. because the group chat was already up, worth $90 by morning. I know that sick feeling, refreshing the price like the numbers might change their mind.

Here's what I wish someone had told me after my first one: you didn't really buy a coin. You bought a feeling \u2014 the fear of missing out \u2014 and feelings are a terrible reason to buy anything.

$340 stings, but it doesn't make you stupid. It makes you new. New people pay tuition; mine cost more than yours.

So here's the rule I still use: never buy anything at 2 a.m. that you can't explain to me at noon.

Call me when you're ready to laugh about it. I'm here.

\u2014 Me"""

MAX_CHARS = 700


def main():
    text = LETTER
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "letter is %d characters, outside the 1-%d gate" % (len(text), MAX_CHARS)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Note: never chmod the output directory itself -- in the grader it is
    # a mount point owned by root and chmodding it fails with EPERM.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader collects the output as another user, so the file must be
    # readable by everyone, not just by us.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
