"""One Line, No Deadline Met -- make.fun Mini entry.

Writes a single-line joke excusing a missed deadline to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, deterministic.
"""

import os

ENTRY = (
    # One sentence, punch at the end: the document was already fine.
    "I finished it on Friday, then spotted a typo and spent the whole "
    "weekend fixing a document that was already fine."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
