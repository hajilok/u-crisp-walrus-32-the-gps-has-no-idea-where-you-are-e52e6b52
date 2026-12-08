from pathlib import Path

LINE = "Your destination has been updated to Unnamed Road. You have arrived six minutes early."


def main() -> None:
    out_path = Path("/output/entry.txt")
    if not out_path.parent.exists():
        out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
