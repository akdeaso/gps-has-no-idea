#!/usr/bin/env python3
"""GPS one-liner entry: the unit gives up, professionally, and starts
commenting on the driver's life choices."""
import os

LINE = "In 200 metres, turn left. After that, I am just a passenger with opinions about your life choices."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
