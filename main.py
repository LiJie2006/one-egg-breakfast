"""Entry for the make.fun bounty "One Egg, One Seriously Upgraded Breakfast".

One egg, one smart addition, sixty seconds in the microwave. This
program prints the recipe line; with MAKEFUN_OUTPUT_DIR set it also
writes the line into entry.txt under that directory.
"""

import os

ENTRY = (
    "Whisk one egg with a spoon of cottage cheese, microwave 60 "
    "seconds in a mug, top with chili crisp — fluffy, "
    "protein-packed, done."
)


def write_copy(directory: str) -> None:
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


def main() -> None:
    # Breakfast first, paperwork (entry.txt) second.
    print(ENTRY)
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        write_copy(directory)


if __name__ == "__main__":
    main()
