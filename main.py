"""One packet, one genius upgrade: one sentence to /output/entry.txt."""
import os

LINE = (
    "Kill the heat, whisk a raw egg yolk into the steaming broth until it "
    "turns glossy and custard-slick, then slide the noodles back through "
    "that golden sauce."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, "sentence must fit the 180-character gate"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
