# SPDX-License-Identifier: MIT
"""Write the Wi-Fi router's one-line confession to /output/entry.txt."""

import os

ENTRY = (
    "I kill the Wi-Fi during the movie's final kiss every night on purpose: "
    "you pause me for snacks, rewind me for subtitles, then act betrayed by "
    "the red light that buffered your romance in 4K."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
