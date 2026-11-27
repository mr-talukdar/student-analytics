import json
from dataclasses import asdict
from pathlib import Path

from student_analytics.analytics import Report


def generate_report(result: Report, out_path: Path) -> None:
    out_path.write_text(json.dumps(asdict(result), indent=2))
