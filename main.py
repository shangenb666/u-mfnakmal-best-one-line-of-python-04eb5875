"""Write the entry line for make.fun's "Best One Line of Python" bounty.

The entry line is itself one line of runnable Python: a FizzBuzz over
1 to 100 built from string multiplication and the `or` fallback, so
"Fizz" times a false condition is an empty string and the number is
printed instead. It runs as written — no imports, no loops, no
statements — and prints all one hundred answers. This wrapper program
only writes that one-liner to entry.txt; standard library only, no
network. The trick worth noting: `"Fizz"*(i%3==0)` multiplies by a
bool, so the empty-string case falls through to `str(i)` via `or`.
"""

import os
import sys
from pathlib import Path

LINE = 'print("\\n".join("Fizz"*(i%3==0)+"Buzz"*(i%5==0) or str(i) for i in range(1,101)))'


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(LINE) <= 200:
        sys.exit("line must be at most 200 characters")
    if LINE.strip() == "":
        sys.exit("line must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
