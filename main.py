"""One Line From Your Suitcase After the Trip — make.fun text entry.

Writes one line spoken by a suitcase right after the trip to entry.txt
in MAKEFUN_OUTPUT_DIR (or /output when the variable is unset).
"""

import os

TEXT = (
    "Tom, I still smell of the three Brie wheels you smuggled home "
    "from Lyon. Air me out tonight, or I tell your mother at Sunday lunch."
)


def main() -> None:
    # Brief gate: UTF-8, one line, 1-160 characters, no explanation.
    # Fail loudly rather than write an entry the grader would reject.
    assert "\n" not in TEXT, "entry text must be exactly one line"
    assert 1 <= len(TEXT) <= 160, f"entry text is {len(TEXT)} chars"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
