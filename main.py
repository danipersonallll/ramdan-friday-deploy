"""One line about deploying on a Friday, written to /output/entry.txt."""
import os

# 71 characters: well under the 140 cap, one clean punch.
LINE = "Deploying on a Friday means your weekend plans now have a status page."
assert 1 <= len(LINE) <= 140


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
