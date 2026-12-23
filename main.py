import os

LINE = (
    "Sorry I'm late \u2014 Miso claimed my warm shoes at 8:47, "
    "stared down my 9 a.m. standup, and fell asleep like she'd approved the delay."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
