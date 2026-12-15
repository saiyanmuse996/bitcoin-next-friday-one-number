import os

ENTRY = (
    "BTC $42,850 on Friday, Dec 18: the BoJ's hike to 1.50% that morning "
    "unwinds yen-funded carry into quadruple witching, forcing leveraged longs to cut."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 160-character gate"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
