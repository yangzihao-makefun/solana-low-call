import os

# SOL near $59-60 on 2026-12-08, down about 19% on the week, repeatedly
# failing to reclaim $62 while $58.70 support keeps getting tested.
# The call: the third test breaks, printing a $57.42 low in 24 hours.
# 126 characters, inside the 180-character gate.
LINE = (
    "$57.42 - SOL keeps failing to reclaim $62, and a third test of "
    "$58.70 support in a -19% week usually breaks before it bounces."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
