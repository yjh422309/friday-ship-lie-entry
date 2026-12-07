"""make.fun entry: The Friday Ship Lie-Off.

Writes the one-line entry (LINE) to entry.txt in the output dir.
The entry is a single sentence; it is written verbatim, with no
trailing newline added, so the file content is exactly the line.
"""
import os

# The entry line: exactly one line, 101 chars, under the 140-char limit.
LINE = "If it breaks, Monday-me will handle it — after two days of rest he'll basically be a senior engineer."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Return the written path so callers can confirm the entry landed.
    return path


if __name__ == "__main__":
    print(main())
