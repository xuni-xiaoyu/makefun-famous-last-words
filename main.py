"""Famous Last Words Before Prod Breaks: one-line entry writer."""

import os

LINE = (
    "It's a one-line config change, staging would only slow us down, "
    "ship it straight to prod and watch the dashboard stay green."
)
LIMIT = 140


def render():
    # Keep the joke to a single line inside the competition limit.
    assert 1 <= len(LINE) <= LIMIT, "entry exceeds the character limit"
    return LINE + "\n"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
