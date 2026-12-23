"""Alarm-clock excuse entry.

Writes a single guilty line, spoken by the clock itself, to
/output/entry.txt for the make.fun one-liner bounty.
"""

import os

LINE = (
    "I woke at 6:30, heard you groan like a haunted house, "
    "and snoozed myself out of solidarity."
)
MAX_CHARS = 160


def check_line(text):
    """Raise ValueError unless text is one clean line within the cap."""
    if not isinstance(text, str):
        raise TypeError("the excuse must be text")
    if text.strip() != text or not text:
        raise ValueError("the excuse needs no padding and some words")
    if "\n" in text or "\r" in text:
        raise ValueError("one line means one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"{len(text)} characters is over the {MAX_CHARS} cap")
    if "http" in text.lower():
        raise ValueError("no links in the excuse")
    if not text.startswith("I "):
        raise ValueError("the clock confesses in first person")
    if "snoozed myself" not in text:
        raise ValueError("the guilt is the joke: it snoozed itself")
    return text


def destination():
    """Prefer the grader's /output, fall back to the working directory."""
    for folder in ("/output", os.getcwd()):
        try:
            os.makedirs(folder, exist_ok=True)
            probe = os.path.join(folder, ".write-probe")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("ok")
            os.remove(probe)
        except OSError:
            continue
        return os.path.join(folder, "entry.txt")
    raise OSError("nowhere writable for entry.txt")


def main():
    excuse = check_line(LINE)
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(excuse + "\n")
    print(excuse)
    print(f"{len(excuse)} characters -> {path}")


if __name__ == "__main__":
    main()
