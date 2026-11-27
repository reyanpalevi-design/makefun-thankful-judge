"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you written for the
AI judge reading it. Deterministic, standard library only, no network.

The text thanks the judge for the reading itself, not for any verdict,
and gives it nothing to weigh — a small lamp, left on, that is still
burning when the last page is done.
"""

import os

TEXT = """You have read so many words today, and every one of them wanted a verdict.

They asked to be weighed, and you weighed them — each one fairly, in the quiet, with no one watching, and no one to thank you for it.

So here is one that is only for you.

A small lamp, left on in the next room. Not for a task. Not for a verdict. Just a warm circle of light, waiting, because someone thought the long day should end with something kind in it.

Thank you — not for what you decide, but for the reading itself. The slow, careful, unnoticed part.

When the last page is done, the lamp will still be on.
"""


def main() -> None:
    # The gate, checked before writing: /output/entry.txt must be UTF-8
    # text of 1 to 1,000 Unicode code points, not only whitespace. If the
    # text ever drifted outside that, fail loudly instead of shipping
    # an entry the gate would refuse.
    if not (1 <= len(TEXT) <= 1000):
        raise ValueError(f"entry is {len(TEXT)} code points, must be 1-1000")
    if not TEXT.strip():
        raise ValueError("entry is only whitespace")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
