"""Washing machine excuse entry.

Writes one first-person line (<=160 chars) to /output/entry.txt,
falling back to ./output/entry.txt when /output is not writable
(local test runs).
"""
import os

LINE = (
    "I ate the grey sock with the hole on purpose: you cram me past the "
    "line, slam my door, blame the spin cycle — that's rent for the "
    "lint trap you never clean."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            print(f"wrote {len(LINE)} chars to {target}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
