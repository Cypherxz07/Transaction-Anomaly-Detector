import pytest
import json
import numpy as np
from src.models import Transaction
from src.report import build_report, save_report

@pytest.fixture
def sample_transactions():
    return [
        Transaction(1, "2026-11-02T10:00:00", "0xabc", "0xdef", 10),
        Transaction(2, "2026-11-02T11:00:00", "0xdef", "0xghi", 500),
        Transaction(3, "2026-11-02T12:00:00", "0xghi", "0xabc", 12),
        Transaction(4, "2026-11-02T13:00:00", "0xabc", "0xjkl", 11),
        Transaction(5, "2026-11-02T14:00:00", "0xjkl", "0xdef", 900),
    ]

def test_build_report(sample_transactions):
    mask = np.array([False, True, False, False, True])
    report = build_report(sample_transactions, mask, method="zscore", threshold=3)
    assert report["total"] == 5 and report["flagged_count"] == 2

def test_right_flagged(sample_transactions):
    mask = np.array([False, True, False, False, True])
    report = build_report(sample_transactions, mask, method="zscore", threshold=3)
    ids = [f["id"] for f in report["flagged"]]
    assert ids == [2, 5]

def test_save_report(sample_transactions, tmp_path):
    mask = np.array([False, True, False, False, True])
    report = build_report(sample_transactions, mask, method="zscore", threshold=3)
    path = tmp_path / "report.json"
    save_report(report, path)
    with open(path, "r") as f:
        result = json.load(f)
    assert result == report and report["flagged_count"] == 2
