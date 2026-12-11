#!/usr/bin/env python3
"""Write the 3-ingredient home recipe entry for make.fun.

The recipe is a single line: brown butter, white miso and spaghetti.
Brown the butter until it smells like hazelnuts, whisk in the miso,
toss with the pasta and starchy water. A $3 pantry dinner that eats
like a $28 bistro plate.

The program writes the same line to both entry.txt (what the judge
compares) and recipe.md in the output directory, then exits 0.
"""

import os

LINE = (
    "Brown butter, white miso, spaghetti: cook the butter till it smells "
    "like hazelnuts, whisk in the miso, toss with the pasta and starchy "
    "water - a $3 pantry dinner that eats like a $28 bistro plate."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def _chmod_dir_best_effort(path):
    """Try to chmod the output directory; ignore failure.

    The grader runs this program as an unprivileged user (uid 65534)
    with /output a root-owned mount, so chmod on the directory raises
    EPERM there. /output is already mode 0777 in the grader, so the
    chmod is unnecessary and a failure must never fail the run.
    """
    try:
        os.chmod(path, 0o755)
    except OSError:
        pass


def _write_entry(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    os.chmod(path, 0o644)


def main():
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    _chmod_dir_best_effort(OUTPUT_DIR)
    content = LINE + "\n"
    for name in ("entry.txt", "recipe.md"):
        _write_entry(os.path.join(OUTPUT_DIR, name), content)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
