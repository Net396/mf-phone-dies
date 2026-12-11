"""Phone dies at 1%: one-line joke."""

import os

JOKE = (
    "At 1% my phone turns Victorian: I dim the screen, whisper "
    "'stay with me,' and type goodbye like it's a telegram."
)


def main() -> None:
    # One breath, at most 140 characters.
    assert 1 <= len(JOKE) <= 140, len(JOKE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
