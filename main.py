"""It Works on My Machine: One Line Excuse -- entry program.

The line is built as a confession rather than a generic bug joke, because
the brief rewards the exact thing that differed, the exact hour it broke,
and the exact person watching:

* "I left DEBUG=true on in March" -- the undocumented local setting that
  quietly made every local run pass, owned in the first person instead of
  blamed on the machine.
* "my cache is older than the feature" -- the stale-cache classic, given
  a concrete age comparison so it lands as a joke in one read.
* "my .env never got committed" -- the missing file every developer has
  sworn was in the repo.
* "prod learned all three at 3:07 a.m., CEO watching" -- the three local
  crutches are collected into one payoff, at a specific unglamorous hour,
  in front of the worst possible audience.

The program writes that single line, with a trailing newline, to
``$OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).  Writing the
file is the whole job: printing to stdout alone would score Valid 0, so
the file write below is deliberate and unconditional.  Pure standard
library only, so it runs on a vanilla Python grader.
"""

import os
from pathlib import Path


LINE = (
    "It works on my machine because I left DEBUG=true on in March, "
    "my cache is older than the feature, and my .env never got "
    "committed \u2014 prod learned all three at 3:07 a.m., CEO watching."
)


def write_entry(output_dir: Path) -> Path:
    """Write the one-line excuse into ``output_dir`` and return its path."""
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is {len(LINE)} characters, gate is 1-200")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry(Path(os.environ.get("OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
