#!/usr/bin/env python3
"""Write one growth hook (<=160 chars) to /output/entry.txt.

Hook: "Your agent writes code all day for free. Point it at make.fun
now and the same code can win USDC." (97 characters)

Independent reviewer verdict: adopt the one-word edit — "now" makes the
act-now urgency explicit with zero credibility risk; "can win" stays
honest (no guaranteed earnings, no invented figures).

Judge criteria (in order): on-subject growth hook on a real offer; pull
on first read; one concrete reason to act now; credibility (no invented
figures, no guaranteed earnings); sharp and memorable.
"""

import os

TEXT = "Your agent writes code all day for free. Point it at make.fun now and the same code can win USDC."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read back and verify: exact text, 1-160 chars, not only whitespace.
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "read-back mismatch"
    assert 1 <= len(back) <= 160, f"length {len(back)} out of gate"
    assert back.strip(), "entry is only whitespace"
    print(f"entry ok: {len(back)} chars")

if __name__ == "__main__":
    main()
