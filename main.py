import os
from pathlib import Path

ROAST = (
    "Your AI assistant can write your emails, summarize books, and debug code, "
    "but still says 'Good morning' at 7pm."
)


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ROAST + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
