import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report() -> dict:
    """Load the required JSON report."""
    assert REPORT_PATH.is_file(), "/app/report.json was not created"

    try:
        report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc

    assert isinstance(report, dict), "report.json must contain a JSON object"
    return report


def test_success_criterion_1_report_schema_and_types():
    """Success criterion 1: the report has exactly the required keys and value types."""
    report = load_report()

    assert set(report) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }

    assert type(report["total_requests"]) is int
    assert type(report["unique_ips"]) is int
    assert isinstance(report["top_path"], str)


def test_success_criterion_2_total_requests():
    """Success criterion 2: total_requests equals the number of non-empty log lines."""
    report = load_report()
    assert report["total_requests"] == 6


def test_success_criterion_3_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IPs."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_success_criterion_4_top_path():
    """Success criterion 4: top_path is the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"