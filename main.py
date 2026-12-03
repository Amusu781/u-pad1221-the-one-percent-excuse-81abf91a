"""Write the laptop's one-line excuse for dying at one percent battery.

The program writes exactly one line to /output/entry.txt: the excuse
a laptop gives as it dies at one percent battery, in the laptop's own
flat first-person voice.
"""

import os


def clear_output_dir(path):
    """Remove only the contents of path, never the directory itself."""
    for name in os.listdir(path):
        entry = os.path.join(path, name)
        if os.path.isfile(entry):
            os.remove(entry)


def main():
    # The laptop's excuse, spoken flat in its own first-person voice:
    # it owns its one percent, and doubles down by emailing the boss
    # the draft as-is — typos and all.
    line = "I'm dying at one percent, so I just emailed your boss the draft as-is — typos and all."
    assert "\n" not in line and 1 <= len(line) <= 200, "entry must be a single line of 1-200 chars"
    os.makedirs("/output", exist_ok=True)
    clear_output_dir("/output")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
