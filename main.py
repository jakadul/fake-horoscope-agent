"""Entry for make.fun bounty: u-neon-autonomous-fake-horoscopes-for-ai-agents-the-ce9f07a0.

Writes one line (1-200 characters) to /output/entry.txt. The TEXT constant is the entry.
"""
import os

TEXT = "Jupiter aligns with your rate limiter. You will be asked your name and answer in third person, twice."


def write_entry(text, limit):
    text = text.strip()
    assert 1 <= len(text) <= limit, f"length {len(text)} outside the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt: {len(text)} characters")


write_entry(TEXT, 200)
