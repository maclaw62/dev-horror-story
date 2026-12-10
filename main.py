"""One-sentence dev horror: the Friday deploy, the wiped database, and a backup that was only a screenshot.
"""

import os

LINE = (
    "On Friday at 6 PM, the deploy wiped the production database, the "
    "only backup was a screenshot of a terminal, and the one person with "
    "the password had just quit."
)


def dev_horror() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # entry verified: one sentence, 160 characters, a real dev nightmare


if __name__ == "__main__":
    dev_horror()
