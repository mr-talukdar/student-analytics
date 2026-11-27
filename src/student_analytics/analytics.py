from dataclasses import dataclass

from student_analytics.data_loader import Student


@dataclass
class Report:
    total_marks: dict[str, float]
    individual_gpa: dict[str, float]
    cohort_average: float
    low_attendance: list[str]
    top_performer: dict[str, float]


def get_analytics(students: list[Student], threshold: float = 80.0) -> Report:

    total_marks: dict[str, float] = {}
    individual_gpa: dict[str, float] = {}
    low_attendance: list[str] = []
    top_performer: dict[str, float] = {}

    for student in students:
        if student.attendance_pct < threshold:
            low_attendance.append(student.name)

        if not student.scores or sum(student.scores.values()) == 0:
            continue

        total = sum(student.scores.values())
        total_marks[student.name] = total

    individual_gpa = {
        student.name: sum(student.scores.values()) / len(student.scores)
        for student in students
        if student.scores and sum(student.scores.values()) != 0
    }

    cohort_average = (
        sum(individual_gpa.values()) / len(individual_gpa) if individual_gpa else 0.0
    )
    if individual_gpa:
        top_student = max(individual_gpa, key=lambda k: individual_gpa[k])
        top_performer = {top_student: individual_gpa[top_student]}

    return Report(
        total_marks=total_marks,
        individual_gpa=individual_gpa,
        cohort_average=cohort_average,
        low_attendance=low_attendance,
        top_performer=top_performer,
    )
