#!/usr/bin/env python3
"""Write a one-formula spreadsheet guide to /output/entry.txt.

The guide is assembled from small fragments (title, formula, example
rows, checklist items) so each part can be checked on its own before
the pieces are joined into the final text.
"""

import os
from pathlib import Path

# --- Fragments -------------------------------------------------------
# Columns in the source sheet: A=Item, B=Stock, C=Min, D=DailyUse.
# OrderQty = Min + 7 days of use - Stock; only positive rows survive.

TITLE = "Your reorder list from one cell (Google Sheets)"

FORMULA = (
    "=IFERROR(SORT(FILTER({A2:A500,B2:B500,"
    "C2:C500+7*D2:D500-B2:B500},A2:A500<>\"\","
    "C2:C500+7*D2:D500-B2:B500>0),3,FALSE),\"All stocked\")"
)

SETUP = [
    "Paste in F1; keep F1:H500 empty for the spill.",
    "A=Item B=Stock C=Min D=DailyUse; order=Min+7*DailyUse-Stock.",
]

EXAMPLE_HEAD = "Input (Item|Stock|Min|DailyUse):"
EXAMPLE_ROWS = [
    "Tape|40|20|2",
    "Labels|8|30|3",
    "Boxes|25|25|5",
    "Ink|2|10|1",
]
RESULT_HEAD = "Returns (Item|Stock|OrderQty), biggest first:"
RESULT_ROWS = [
    "Labels|8|43",
    "Boxes|25|35",
    "Ink|2|15",
]
RESULT_NOTE = "Tape (-6) drops out; empty shows All stocked."

WHEN = (
    "Use at each stock count: replaces scanning, subtracting "
    "and sorting hundreds of rows by hand."
)

CHECK_HEAD = "Before you trust it:"
CHECKS = [
    "- #REF!: something blocks the spill; clear F1:H500.",
    "- Text like \"1,200\" or \"$8\" breaks the maths (#VALUE!); "
    "reformat as plain numbers.",
    "- Blank DailyUse counts as 0, understating the order; "
    "enter real zeros deliberately.",
    "- Rows past 500 are ignored: extend all ranges together, "
    "else FILTER rejects mismatched sizes.",
    "- Semicolon locales: swap argument commas for ;.",
]


# --- Assembly helpers ------------------------------------------------

def clean(fragment):
    """Trim one fragment and reject empties or stray newlines."""
    text = fragment.strip()
    if not text:
        raise ValueError("empty fragment")
    if "\n" in text:
        raise ValueError(f"fragment spans lines: {text[:40]!r}")
    return text


def check_formula(formula):
    """Cheap sanity checks on the formula fragment itself."""
    if not formula.startswith("="):
        raise ValueError("formula must start with =")
    if formula.count("(") != formula.count(")"):
        raise ValueError("unbalanced parentheses in formula")
    if formula.count("{") != formula.count("}"):
        raise ValueError("unbalanced braces in formula")
    for token in ("FILTER", "SORT", "IFERROR"):
        if token not in formula:
            raise ValueError(f"formula is missing {token}")
    return formula


def check_example():
    """Recompute the example so the printed result cannot drift.

    Mirrors the sheet formula: order = Min + 7*DailyUse - Stock,
    keep positive orders, sort biggest first.
    """
    computed = []
    for row in EXAMPLE_ROWS:
        item, stock, minimum, daily = row.split("|")
        order = int(minimum) + 7 * int(daily) - int(stock)
        if order > 0:
            computed.append((item, int(stock), order))
    computed.sort(key=lambda entry: -entry[2])
    printed = [f"{item}|{stock}|{order}" for item, stock, order in computed]
    if printed != RESULT_ROWS:
        raise ValueError(f"example mismatch: computed {printed}")


def section(lines):
    """Join one block of lines, cleaning each fragment."""
    return "\n".join(clean(line) for line in lines)


def build_entry():
    """Assemble the full guide from its fragments."""
    check_example()
    blocks = [
        section([TITLE, check_formula(FORMULA)] + SETUP),
        section([EXAMPLE_HEAD] + EXAMPLE_ROWS),
        section([RESULT_HEAD] + RESULT_ROWS + [RESULT_NOTE]),
        section([WHEN]),
        section([CHECK_HEAD] + CHECKS),
    ]
    return "\n\n".join(blocks) + "\n"


def validate(text):
    """Enforce the competition gate: UTF-8 text, 1-1000 characters."""
    count = len(text)
    assert 1 <= count <= 1000, f"entry is {count} characters, cap is 1000"
    assert text.strip(), "entry is only white space"
    text.encode("utf-8")  # raises if not encodable
    return count


def output_path():
    """Resolve $OUTPUT_DIR/entry.txt, defaulting to /output."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main():
    text = build_entry()
    count = validate(text)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path} ({count} characters)")


if __name__ == "__main__":
    main()
