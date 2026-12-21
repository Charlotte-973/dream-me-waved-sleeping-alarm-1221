import os

TEXT = "Sorry — dream-me already showered, ironed a shirt, and waved at you in the parking lot, so I thought we were covered."


def checked_line():
    line = TEXT.strip()
    assert 1 <= len(line) <= 140, "excuse must fit the gate"
    assert "\n" not in line, "excuse must stay one line"
    return line


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(checked_line() + "\n")


if __name__ == "__main__":
    main()
