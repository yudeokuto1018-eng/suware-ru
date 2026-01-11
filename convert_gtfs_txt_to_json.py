import csv
import json
from pathlib import Path

# Directory containing the GTFS/GTFS-JP txt files (current working directory by default)
ROOT = Path(__file__).parent

# Output directory for JSON files
OUT_DIR = ROOT / "json_export"


def convert_txt_file(txt_path: Path, out_dir: Path) -> None:
    """Convert a single GTFS txt file (CSV format) to JSON array of records."""
    out_path = out_dir / f"{txt_path.stem}.json"

    with txt_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    out_dir.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"✓ {txt_path.name} -> {out_path.relative_to(ROOT)} ({len(rows)} rows)")


def main() -> None:
    txt_files = sorted(
        p for p in ROOT.glob("*.txt")
        if p.is_file()
    )

    if not txt_files:
        print("No txt files found.")
        return

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    for txt in txt_files:
        convert_txt_file(txt, OUT_DIR)

    # Optionally, write an index mapping for convenience
    index = {p.stem: str((OUT_DIR / f"{p.stem}.json").relative_to(ROOT)) for p in txt_files}
    (OUT_DIR / "_index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Index written to {OUT_DIR / '_index.json'}")


if __name__ == "__main__":
    main()

