from pathlib import Path

LINE = "You are on the fastest route to whichever town appears first, arriving at 7:14 PM."


def main() -> None:
    out_path = Path("/output/entry.txt")
    if not out_path.parent.exists():
        out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
