"""Write the one-line recipe entry for the make.fun bounty.

The grader runs this program and reads /output/entry.txt. The file
must hold exactly one UTF-8 line of 1 to 160 characters: a home
recipe built from three cheap ingredients plus the one small trick
that makes it taste expensive.
"""

import os

# Three ordinary ingredients anyone can buy: cremini mushrooms,
# butter and thyme. The elevating trick is a dry, untouched sear,
# cut-side down, so the mushrooms brown deeply instead of steaming
# in their own liquid; only then does butter enter, foaming with
# the thyme for basting. Two explicit butter stages, no steak.
ENTRY_LINE = (
    "Cremini mushrooms, butter, thyme: sear halved cut-side down, "
    "dry, untouched, till deeply browned, baste in foaming thyme "
    "butter — steakhouse savor, no steak."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_line(line: str) -> None:
    """Fail loudly if the line ever breaks the gate's own rules."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry line is {len(line)} characters, gate is 1-160")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-empty line")


def main() -> None:
    """Create the output directory and write the single entry line."""
    check_line(ENTRY_LINE)
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        target = OUTPUT_PATH
    except OSError:
        # Local test runs may not be able to create /output; fall back
        # to a plain output folder beside the program instead of dying.
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
