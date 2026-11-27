import argparse
import numpy as np
from src.ingest import stream_transactions, IngestError
from src.detectors import ZScoreDetector, ThresholdDetector
from src.report import build_report, print_report, save_report

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True)
    parser.add_argument("--method", choices=["zscore", "threshold"], default="zscore")
    parser.add_argument("--threshold", type=float, default=3)
    parser.add_argument("--output", default="data/report.json")
    return parser.parse_args()

def main():
    args = parse_args()
    try:
        transactions = list(stream_transactions(args.file))
    except IngestError as e:
        print(e)
        return
    array = np.array([t.value for t in transactions])
    if args.method == "zscore":
        detector = ZScoreDetector(args.threshold)
    else:
        detector = ThresholdDetector(args.threshold)
    mask = detector.detect(array)
    report = build_report(transactions, mask, args.method, args.threshold)
    print_report(report)
    save_report(report, args.output)

if __name__ == "__main__":
    main()