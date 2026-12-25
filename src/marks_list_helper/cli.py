"""Command-line interface for Marks List Helper."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from .core import parse_marks_csv, summarise


def _format(value: float | None) -> str:
    return "-" if value is None else f"{value:g}"


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="marks-list-helper",
        description="Validate and summarise a student marks CSV file.",
    )
    parser.add_argument("csv_file", help="Path to the marks CSV file")
    parser.add_argument(
        "--maximum",
        type=float,
        required=True,
        help="Maximum marks available",
    )
    args = parser.parse_args(argv)
    try:
        rows = parse_marks_csv(args.csv_file, maximum=args.maximum)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    summary = summarise(rows)
    print(f"Students: {summary.students}")
    print(f"Present: {summary.present}")
    print(f"Absent: {summary.absent}")
    print(f"Highest: {_format(summary.highest)}")
    print(f"Lowest: {_format(summary.lowest)}")
    print(f"Average: {_format(summary.average)}")
    print(f"Median: {_format(summary.median)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
