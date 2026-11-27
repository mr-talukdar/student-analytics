import argparse
import sys
from pathlib import Path

from pydantic import ValidationError

from student_analytics.analytics import get_analytics
from student_analytics.data_loader import load_data
from student_analytics.report_generator import generate_report


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Student Analytics CLI")
    parser.add_argument(
        "-i",
        "--input",
        type=Path,
        required=True,
        help="THe path to the raw json file",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        required=True,
        help="The path to output the report",
    )
    parser.add_argument(
        "-t",
        "--threshold",
        type=float,
        default=80.0,
        help="Minimum attendance percentage threshold",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:

    args = parse_args(argv)
    try:
        students = load_data(args.input)
        report = get_analytics(students, args.threshold)
        generate_report(report, args.output)
        print(f"Report generated on {args.output}")
    except (ValueError, FileNotFoundError, ValidationError) as err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)
