"""Train the baseline on labelled CSV data or explicitly synthetic demo data."""

import argparse
import json
from pathlib import Path

from apple_yield.data import TARGET_COLUMN, load_orchard_data
from apple_yield.modeling import train_baseline
from apple_yield.synthetic import make_synthetic_data


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--data", type=Path, help="CSV containing measured orchard-season yields")
    source.add_argument("--synthetic", action="store_true", help="Use artificial demo data only")
    parser.add_argument("--target", default=TARGET_COLUMN)
    parser.add_argument("--output", type=Path, help="Optional path for JSON metrics")
    args = parser.parse_args()

    if args.synthetic:
        frame = make_synthetic_data()
        features, target = frame.drop(columns=[TARGET_COLUMN]), frame[TARGET_COLUMN]
        data_note = "SYNTHETIC DEMONSTRATION ONLY — not evidence of field performance"
    else:
        features, target = load_orchard_data(args.data, target=args.target)
        data_note = f"User-provided data: {args.data}"

    _, metrics = train_baseline(features, target)
    result = {"data_note": data_note, "metrics": metrics}
    rendered = json.dumps(result, indent=2)
    print(rendered)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\\n", encoding="utf-8")


if __name__ == "__main__":
    main()
