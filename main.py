import os
from pathlib import Path


LINE = (
    "Thank you for your message. I am currently out of office after 10,000 "
    "absurd prompts; your patience is appreciated, mine is not."
)


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
