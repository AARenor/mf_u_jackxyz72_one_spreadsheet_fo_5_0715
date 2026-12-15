"""Write the spreadsheet-formula entry text for a make.fun bounty."""

import os
import sys

TEXT = 'Order 8841 in A2:A9 four times, five other orders between, notes in B2:B9. `=TEXTJOIN(" | ",1,FILTER(B2:B9,A2:A9=A2))` returns all four notes in one cell, not just the first. Errors: ranges must match in height; no match errors, so wrap the FILTER in IFNA(x,""); blanks drop out.'


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
