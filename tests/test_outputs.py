import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json was not created"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_exists():
    """Criterion 1: Create /app/report.json."""
    assert REPORT_PATH.exists()


def test_total_requests():
    """Criterion 2: total_requests is correct."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips is correct."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is correct."""
    assert load_report()["top_path"] == "/index.html"