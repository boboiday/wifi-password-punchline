#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Signal note: one household secret, preserved by mutual embarrassment and a blinking amber light.
"""

from pathlib import Path

JOKE = (
    "Nobody will reset our router: the Wi-Fi password is Dad's birthday, "
    "and resetting it admits we forgot."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
