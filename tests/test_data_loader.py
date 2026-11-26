import json
from pathlib import Path

import pytest

from student_analytics.data_loader import Student, load_data


@pytest.fixture
def valid_students_file(tmp_path: Path) -> Path:
    sample_payload = [
        {
            "student_id": "STU-101",
            "name": "Aarav Sharma",
            "department": "Computer Science",
            "attendance_pct": 92.5,
            "scores": {
                "algorithms": 88.0,
                "databases": 91.5,
            },
        }
    ]
    file_path = tmp_path / "valid_students.json"
    file_path.write_text(json.dumps(sample_payload), encoding="utf-8")
    return file_path


def test_load_data_valid_json(valid_students_file: Path) -> None:
    data = load_data(valid_students_file)
    assert len(data) == 1
    assert isinstance(data[0], Student)
    assert data[0].student_id == "STU-101"
    assert data[0].scores["algorithms"] == 88.0


def test_load_data_missing_file_raises_error(tmp_path: Path) -> None:
    missing_path = tmp_path / "doesnt_exist.json"
    with pytest.raises(FileNotFoundError):
        load_data(missing_path)
