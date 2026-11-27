import src.ingest as ing
import pytest
import json

def test_missing_file_raises():
    with pytest.raises(ing.IngestError):
        ing.load_transactions("nope.json")

def test_bad_json(tmp_path):
    bad_json_file = tmp_path / "bad.json"
    bad_json_file.write_text("not valid json")

    with pytest.raises(ing.IngestError):
        ing.load_transactions(bad_json_file)

def test_malformed_record(tmp_path):
    path = tmp_path / "malformed.json"
    records = [{"id": 1, "timestamp": "2026-11-02T10:00:00", "receiver": "0xdef", "value": 10}]  # no "sender"
    path.write_text(json.dumps(records))

    with pytest.raises(ing.IngestError):
        list(ing.stream_transactions(path))

def test_valid_file(tmp_path):
    path = tmp_path / "valid.json"
    records = [
        {"id": 1, "timestamp": "2026-11-02T10:00:00", "sender": "0xabc", "receiver": "0xdef", "value": 10},
        {"id": 2, "timestamp": "2026-11-02T11:00:00", "sender": "0xdef", "receiver": "0xghi", "value": 25.5},
        {"id": 3, "timestamp": "2026-11-02T12:00:00", "sender": "0xghi", "receiver": "0xabc", "value": 40},
    ]
    path.write_text(json.dumps(records))

    result = list(ing.stream_transactions(path))
    assert len(result) == 3