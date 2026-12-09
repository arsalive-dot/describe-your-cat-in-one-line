"""Describe Your Cat in One Line — writes the entry line to /output/entry.txt."""

import os

LINE = "My cat Miso, grey tabby, one torn ear, stole my chair, my side of the bed, and the basil plant, which she ate leaf by leaf while staring at me like I was the intruder in her flat."


def main():
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
