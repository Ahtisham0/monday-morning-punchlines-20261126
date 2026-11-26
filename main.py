"""Monday Morning Punchlines: one joke about Monday mornings.

Writes a single original joke to /output/entry.txt (1-200 chars).
"""
import os

JOKE = "I set five alarms for Monday morning. They formed a union and went on strike."

def main():
    text = JOKE.strip()
    assert 1 <= len(text) <= 200, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
