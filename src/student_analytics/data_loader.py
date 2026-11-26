import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Student:
    student_id: str
    name: str
    department: str
    attendance_pct: float
    scores: dict[str, float]


def load_data(path: Path) -> list[Student]:

    students_raw_data = json.loads(path.read_text("utf-8"))

    students = [
        Student(
            student_id=item["student_id"],
            name=item["name"],
            department=item["department"],
            attendance_pct=item["attendance_pct"],
            scores=item["scores"],
        )
        for item in students_raw_data
    ]
    return students
