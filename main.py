#!/usr/bin/env python3
"""Last Words at 1 Percent — writes the phone's final line to /output/entry.txt."""
import os

LINE = "I've been at 1% for twenty minutes out of pure spite, and my last act is taking your unsent apology and your 47 open tabs down with me."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
