from pathlib import Path

LINE = (
    "BTC $43,850 on Friday Dec 18: spot ETF outflows and thin year-end "
    "liquidity leave bids too light to absorb leveraged long liquidations."
)


def validate(line: str) -> str:
    line = " ".join(line.split())
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1 to 160 characters, got {len(line)}")
    if "$" not in line:
        raise ValueError("entry must name one exact dollar price")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
