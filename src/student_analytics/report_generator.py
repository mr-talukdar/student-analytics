import json
from pathlib import Path

from student_analytics.analytics import Report

report: dict[str, float] = {}


def generate_report(result: Report, path: Path) -> None:

    report = {
        "total_marks": result.total_marks,
        "individual_gpa": result.individual_gpa,
        "cohort_average": result.cohort_average,
        "top_performer": result.top_performer,
        "low_attendance": result.low_attendance,
    }
    path.write_text(json.dumps(report, indent=2))
