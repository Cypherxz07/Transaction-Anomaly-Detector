import json
from src.models import Transaction

class IngestError(Exception):
    pass

def load_transactions(file_path):
    try:
        with open(file_path, "r") as f:
            data = json.load(f)
    except FileNotFoundError as e:
        raise IngestError(f"Ingestion failed: The file at '{file_path}' could not be found.") from e
    except json.JSONDecodeError as e:
        raise IngestError(f"Ingestion failed: '{file_path}' contains invalid JSON (Error at line {e.lineno}, col {e.colno}).") from e

    return data

def validate(record):
    expected_keys = {"id", "timestamp", "sender", "receiver", "value"}

    if not expected_keys.issubset(record.keys()):
        missing = expected_keys - record.keys()
        raise IngestError(f"Validation failed: Missing keys {missing}")

    if not isinstance(record["value"], (int, float)):
        raise IngestError(f"Value {record['value']} is not a number.")

def stream_transactions(file_path):
    records = load_transactions(file_path)
    for record in records: 
        validate(record)
        yield Transaction(**record)