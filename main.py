"""Write the competition artifact (entry.txt) to the output directory.

The entry is a single plain-text line describing a one-egg breakfast upgrade.
The text lives in entry.txt beside this script; main.py copies it verbatim so
the program is fully deterministic: identical input bytes in, identical output
bytes out on every run. Stdlib only, no network, no clock, no randomness.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")

    # Read the exact UTF-8 bytes of the entry and write them out unchanged.
    with open(source, "r", encoding="utf-8") as f:
        text = f.read()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print("wrote {} ({} chars)".format(out_path, len(text)))


if __name__ == "__main__":
    main()
