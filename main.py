#!/usr/bin/env python3
"""One sentence, at most 25 words and 160 characters, in the voice of an online store review of being an adult: witty, painfully honest, true for almost everyone.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "One star: adulthood promised freedom and delivered a subscription to bills, laundry, and meetings about meetings — would not recommend, cannot cancel."


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
