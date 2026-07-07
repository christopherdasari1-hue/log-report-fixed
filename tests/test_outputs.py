import json
from pathlib import Path


def test_report_file_exists():
    """Criterion 1: The agent produces a JSON report at /app/report.json."""
    assert Path("/app/report.json").exists(), "/app/report.json not found"


def test_total_requests():
    """Criterion 2: total_requests equals 6."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["total_requests"] == 6, f"expected 6, got {data.get('total_requests')}"


def test_unique_ips():
    """Criterion 3: unique_ips equals 3."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["unique_ips"] == 3, f"expected 3, got {data.get('unique_ips')}"


def test_top_path():
    """Criterion 4: top_path is /index.html."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == "/index.html", f"expected /index.html, got {data.get('top_path')}"
