"""Write one line -- a cat's name and why it is called that -- to entry.txt.

Stdlib only. Tries $MAKEFUN_OUTPUT_DIR first, then /output/entry.txt,
then the script's own directory, each in its own try/except OSError.
Never touches /output itself (no mkdir, no chmod, no recreate).
"""

import os
import sys

LINE = (
    "My cat is called Biscuit because the day I brought him home he "
    "climbed into the biscuit tin, fell asleep in the crumbs, and woke "
    "up looking so proud of himself that the name stuck."
)


def main() -> int:
    text = LINE + "\n"
    data = text.encode("utf-8")

    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    targets.append(os.path.join(here, "entry.txt"))

    last_error = None
    for target in targets:
        try:
            with open(target, "wb") as handle:
                handle.write(data)
            try:
                os.chmod(target, 0o644)
            except OSError:
                pass
            return 0
        except OSError as exc:
            last_error = exc
            continue

    print("failed to write entry.txt: %s" % last_error, file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
