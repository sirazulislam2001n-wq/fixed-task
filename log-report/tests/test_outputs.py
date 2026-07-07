import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    """Shared helper: load and parse the report JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_total_requests():
    """Success criterion 2: total_requests equals the number of log lines."""
    report = _load_report()
    assert report.get("total_requests") == 6, (
        f"expected total_requests=6, got {report.get('total_requests')}"
    )


def test_report_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IPs."""
    report = _load_report()
    assert report.get("unique_ips") == 3, (
        f"expected unique_ips=3, got {report.get('unique_ips')}"
    )


def test_report_top_path():
    """Success criterion 4: top_path equals the most frequently requested path."""
    report = _load_report()
    assert report.get("top_path") == "/index.html", (
        f"expected top_path='/index.html', got {report.get('top_path')}"
    )
