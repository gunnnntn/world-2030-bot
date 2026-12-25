"""Write the one-line 2030 prediction entry to entry.txt (stdlib only)."""

import os

# One punch, one everyday scene: punishment becomes homework.
LINE = "In 2030, parents will punish their kids by making the Wi-Fi password the answers to their math homework."


def main():
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE and "\r" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
