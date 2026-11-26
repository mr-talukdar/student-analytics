# Student Performance Analytics CLI

A modular command-line interface (CLI) built in Python to ingest student academic records, compute cohort performance metrics, and export structured JSON analytics reports.

## Architecture & Project Structure

The project follows a standard `src/` layout with strict separation of responsibilities across modules:

```text
student-analytics/
├── src/
│   └── student_analytics/
│       ├── __init__.py
│       ├── main.py              # CLI entry point and pipeline orchestration
│       ├── data_loader.py       # Data ingestion, parsing, and schema models
│       ├── analytics.py         # Pure domain calculations (GPAs, averages, flags)
│       └── report_generator.py  # Output serialization and file writing
├── data/
│   └── students.json            # Input dataset
├── tests/
│   ├── test_analytics.py        # Unit tests for domain logic & edge cases
│   └── test_data_loader.py      # Boundary tests for file loading
├── output/                      # Generated JSON reports
└── pyproject.toml               # Build configuration, dependencies, and CLI entry points
```

### Data Flow
1. **`data_loader.py`**: Reads JSON records from disk and maps them into typed `Student` models.
2. **`analytics.py`**: Processes `list[Student]` using pure, deterministic functions to compute per-student GPAs, total marks, overall cohort average, top performer, and low-attendance flags.
3. **`report_generator.py`**: Serializes the computed `Report` object into formatted JSON on disk.
4. **`main.py`**: Wires the pipeline together and exposes the `student-analytics` console script.

## Prerequisites

- Python `>= 3.11`
- `pip` and `venv`

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd student-analytics
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install the package in editable mode with test dependencies:**
   ```bash
   pip install -e . pytest
   ```

## Usage

Run the installed CLI command from the project root:

```bash
student-analytics
```

By default, this reads student records from `data/students.json` and writes the computed analytics report to `output/result.json`.

## Running Tests

Execute the `pytest` test suite with verbose output:

```bash
pytest -v
```