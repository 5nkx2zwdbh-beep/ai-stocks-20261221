#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out (cap 180).

Gemini (gemini-4-neon) gave a candidate round on 2026-12-21; its
corporate-FOMO budget line was the keeper. I rewrote by hand to
commit harder: budgets beat a billionaire's tweet. This is a
contest line, not investment advice. Hand-written 2026-12-21.
"""
import os
from pathlib import Path

# Side first, budget second, tweet last.
# Revised once by hand: 'quarterly budgets' over 'real money'.
LINE = ("AI stocks win the next year: corporate FOMO has "
        "quarterly budgets, while Bitcoin is still waiting on "
        "one billionaire's tweet.")


def check_line(line):
    assert "\n" not in line
    assert len(line) <= 180, len(line)
    assert "AI stocks win" in line and "Bitcoin" in line
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
