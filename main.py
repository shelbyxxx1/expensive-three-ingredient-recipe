import os
from pathlib import Path


# Lemon juice, stirred in off the heat, sets the cream.
# Three ingredients only: heavy cream, sugar, lemon juice.
RECIPE = (
    "Lemon posset: gently boil 1 cup heavy cream + 1/4 cup sugar 3 min; "
    "stir in 2 tbsp lemon juice off heat. Chill 3 hr: silky, tangy set cream."
)


# Output goes to MAKEFUN_OUTPUT_DIR, or /output by default.
def main():
    entry_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt")
    previous_umask = os.umask(0o022)
    try:
        entry_path.parent.mkdir(parents=True, exist_ok=True)
        entry_path.write_text(RECIPE + "\n", encoding="utf-8", newline="\n")
        entry_path.chmod(0o644)
    finally:
        os.umask(previous_umask)


# The entry writes exactly one line plus a trailing newline.
if __name__ == "__main__":
    main()
