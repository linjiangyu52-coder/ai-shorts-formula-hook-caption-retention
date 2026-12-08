#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula (hook template, caption system, retention beat map
and tool chain, applied beat by beat to the example Short "I Let My AI
Farm a Testnet While I Slept") to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
not only white space. The program enforces the gate itself and fails
loudly instead of writing an invalid entry.
Standard library only, no network, deterministic.
"""

import os

FORMULA = (
    "HOOK 0-2s: alarm 06:00+hidden balance; 'My AI farmed while I slept "
    "- what'd it make?' CAPTIONS: word-by-word, bold white, yellow "
    "$/times, low-centre. BEATS: 6s 02:00, 12s 03:30, 18s 05:00, 22s "
    "failure, 26s reveal + tomorrow Q. TOOLS: GPT+ElevenLabs+CapCut, "
    "9:16/30fps, cut 1.5s."
)


def main() -> None:
    text = FORMULA.strip()
    if not (1 <= len(text) <= 280) or not text.strip():
        raise SystemExit(f"gate failed: entry is {len(text)} chars, need 1-280")
    print(f"entry: {len(text)} chars")
    print(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
