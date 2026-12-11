import os
from pathlib import Path

LINE = (
    "Your session expired while you fetched the 2FA code I demanded. I waited "
    "through 38 fields, torched your essay on Submit, kept only your zip code, "
    "and asked if you feel safer."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("Entry must be a single line.")
    if not (1 <= len(LINE) <= 199) or not LINE.strip():
        raise ValueError(f"Entry length must be 1-199 non-whitespace chars, got {len(LINE)}.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
