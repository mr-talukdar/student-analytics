from pathlib import Path

import pytest

from student_analytics.main import main, parse_args


def test_parse_args_custom_flags() -> None:
    args = parse_args(["-i", "custom.json", "-o", "out.json", "-t", "75.5"])
    assert args.input == Path("custom.json")
    assert args.output == Path("out.json")
    assert args.threshold == 75.5


def test_main_missing_input_exits_with_error(
    capsys: pytest.CaptureFixture[str],
    tmp_path: Path,
) -> None:
    output_path = tmp_path / "report.json"
    with pytest.raises(SystemExit) as exc_info:
        main(["--input", "does_not_exist.json", "-o", str(output_path)])
    assert exc_info.value.code == 1
    assert "Error:" in capsys.readouterr().err


def test_main_missing_required_flag_exits_with_usage_error(
    capsys: pytest.CaptureFixture[str],
) -> None:
    with pytest.raises(SystemExit) as exc_info:
        main(["--input", "does_not_exist.json"])

    assert exc_info.value.code == 2
    assert "required: -o/--output" in capsys.readouterr().err
