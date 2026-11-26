from student_analytics.analytics import get_analytics
from student_analytics.data_loader import load_data
from student_analytics.report_generator import generate_report
from pathlib import Path


def main() -> None:
    students = load_data(Path("data/students.json"))
    report = get_analytics(students)
    generate_report(report, Path("output/result.json"))
