from pathlib import Path
from typing import Annotated

from pydantic import BaseModel, Field, TypeAdapter

Score = Annotated[float, Field(ge=0.0, le=100.0)]


class Student(BaseModel):
    student_id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    department: str = Field(min_length=1)
    attendance_pct: float = Field(ge=0.0, le=100.0)
    scores: dict[str, Score] = Field(default_factory=dict)


STUDENT_TYPE_VALIDATOR = TypeAdapter(list[Student])


def load_data(path: Path) -> list[Student]:

    # students = [Student.model_validate(student) for student in students_raw_data]
    students = STUDENT_TYPE_VALIDATOR.validate_json(path.read_text("utf-8"))
    return students
