from pathlib import Path

LINE = (
    "BTC $43,850 on Friday Dec 18: spot ETF outflows and thin year-end "
    "liquidity leave bids too light to absorb leveraged long liquidations."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
