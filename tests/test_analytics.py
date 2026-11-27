import pytest

from student_analytics.analytics import get_analytics
from student_analytics.data_loader import Student


@pytest.fixture
def sample_cohort() -> list[Student]:
    return [
        Student(
            student_id="S1",
            name="Aarav",
            department="CS",
            attendance_pct=90.0,
            scores={"math": 80.0, "cs": 100.0},  # total: 180.0, gpa: 90.0
        ),
        Student(
            student_id="S2",
            name="Rohan",
            department="ECE",
            attendance_pct=70.0,
            scores={"math": 60.0, "cs": 80.0},  # total: 140.0, gpa: 70.0
        ),
        Student(
            student_id="S3",
            name="Meera",
            department="DS",
            attendance_pct=75.0,
            scores={},  # skipped in GPA/average, low attendance
        ),
    ]


def test_get_analytics_valid_cohort(sample_cohort: list[Student]) -> None:
    test_report = get_analytics(
        sample_cohort,
    )

    assert test_report.low_attendance == ["Rohan", "Meera"]
    assert test_report.total_marks == {"Aarav": 180, "Rohan": 140}
    assert test_report.individual_gpa == {"Aarav": 90, "Rohan": 70}
    assert test_report.top_performer == {"Aarav": 90}
    assert test_report.cohort_average == 80


def test_get_analytics_all_empty_scores() -> None:
    test_report = get_analytics(
        [
            Student(
                student_id="S1",
                name="Meera",
                department="DS",
                attendance_pct=85.0,
                scores={},
            )
        ]
    )
    assert test_report.cohort_average == 0.0
    assert test_report.individual_gpa == {}
    assert test_report.top_performer == {}


def test_get_analytics_empty_student_list() -> None:
    test_report = get_analytics([])
    assert test_report.cohort_average == 0.0
    assert test_report.low_attendance == []
    assert test_report.top_performer == {}
