import json

def build_report(transactions, mask, method, threshold):
    flagged = [t for t, is_anomaly in zip(transactions, mask) if is_anomaly]
    total = len(transactions)
    flagged_list = [{"id": t.id, "timestamp": t.timestamp, "value": t.value} for t in flagged]
    flagged_count = len(flagged_list)
    report = {
        "method": method, 
        "threshold": threshold, 
        "total": total, 
        "flagged_count": flagged_count, 
        "flagged": flagged_list
    }
    return report

def print_report(report):
    print(f"Method: {report['method']}")
    print(f"Threshold: {report['threshold']}")
    print(f"Total transactions: {report['total']}")
    print(f"Flagged: {report['flagged_count']}")

    for flagged in report["flagged"]:
        print(f"Transaction {flagged['id']} at {flagged['timestamp']} was flagged (value: {flagged['value']}).")

def save_report(report, file_path):
    with open(file_path, mode="w") as f:
        json.dump(report, f, indent=2)