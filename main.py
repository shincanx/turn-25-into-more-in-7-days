import os

# One line, 180 chars: $25 -> ingredients -> 40 brownies at 60c each ->
# $2 a piece at the office park at noon -> $80 by Friday -> bake double
# with the profit. Concrete route, real week math, first step starts now.
LINE = "Turn the $25 into flour, sugar and eggs, bake 40 brownies for 60¢ each, sell them at $2 outside the office park at noon — $80 in by Friday, then bake twice as many with the profit."


def main():
    text = LINE.strip()
    assert text and "\n" not in text and 1 <= len(text) <= 240
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
