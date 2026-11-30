import os
from pathlib import Path

ROAST = (
    "Tech promised to save us time, so now we spend it updating apps, charging watches, "
    "and telling the fridge it is not a therapist."
)


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ROAST + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
