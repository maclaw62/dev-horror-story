"""One-line entry for make.fun — a developer horror story in exactly one sentence."""

import os

ENTRY = "On a Friday night, Maya deployed to production, watched the database vanish with no backup in sight, and realized the only copy of three years of customer data was the one she'd just deleted."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)

if __name__ == "__main__":
    main()
