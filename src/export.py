import argparse
import csv
import json
import sys
from pathlib import Path

from analysis import analyze

DEFAULT = Path(__file__).resolve().parents[1] / "examples" / "input.json"


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate key")
    return dict(pairs)


def build(data):
    if not isinstance(data, dict) or data.get("status") != "complete":
        raise ValueError("incomplete input; stop for human review")
    records = data.get("records")
    if not isinstance(records, list) or not 1 <= len(records) <= 5000:
        raise ValueError("expected 1–5000 records")
    if not all(isinstance(r, dict) for r in records):
        raise ValueError("expected objects")
    return analyze(data)


def main():
    parser = argparse.ArgumentParser(description="Local JSON only. No requests.")
    parser.add_argument("--input", type=Path, default=DEFAULT)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        if not args.input.is_file() or args.input.stat().st_size > 2_000_000:
            raise ValueError("expected file up to 2 MB")
        rows = build(
            json.loads(args.input.read_text(encoding="utf-8"), object_pairs_hook=unique)
        )
        payload = json.dumps(rows, ensure_ascii=False, indent=2, allow_nan=False)
        args.out.mkdir(parents=True, exist_ok=False)
        with (args.out / "report.csv").open("x", encoding="utf-8", newline="") as fp:
            writer = csv.DictWriter(fp, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        (args.out / "report.json").write_text(payload + "\n", encoding="utf-8")
        print(f"{len(rows)} rows | report.csv + report.json")
    except FileExistsError:
        sys.exit("Choose a new output directory.")
    except (OSError, ValueError, TypeError, KeyError, OverflowError, RecursionError):
        sys.exit(
            "Stopped: check local file, schema and authorization. Do not use partial files."
        )


if __name__ == "__main__":
    main()
