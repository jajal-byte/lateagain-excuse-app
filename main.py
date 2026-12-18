"""Funniest Excuse for Being Late to Work — writes the entry to /output/entry.txt."""
import os

LINE = "LateAgain turns your worst morning into one perfect excuse. Tap once and get a boss-ready line in seconds — wrong funeral, CEO in the lift, toddler hostage negotiations — written in your voice, timed to your commute, never repeated twice. Pick a tone (sheepish, deadpan, legally distinct), preview it at 9:04, and send it before your manager finishes typing 'where are you?' Free forever. Dignity sold separately."
assert 1 <= len(LINE) <= 500

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
