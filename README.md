# Transaction Anomaly Detector

## Problem

The tool flags abnormal transactions in a dataset.

## Setup

``` bash
pip install -r requirements.txt
```

## Generate data

``` bash
python src/generate.py
```

## Run

``` bash
python -m src.cli --file data/transactions.json --method zscore --threshold 3
python -m src.cli --file data/transactions.json --method threshold --threshold 100
```

For `threshold`, the value is a fixed limit, not a z-score. The report is also saved to `data/report.json` (change it with `--output`).

## Sample output

```
running detect
finished detect
detect ran in 0.006820201873779297 seconds
Method: zscore
Threshold: 3.0
Total transactions: 1000
Flagged: 10
Transaction 40 at 2026-11-02T16:00:00 was flagged (value: 393.6890963350536).
Transaction 80 at 2026-11-02T08:00:00 was flagged (value: 474.15992797928317).
Transaction 181 at 2026-11-02T13:00:00 was flagged (value: 578.6969565554996).
Transaction 198 at 2026-11-02T06:00:00 was flagged (value: 592.6720997771524).
Transaction 332 at 2026-11-02T20:00:00 was flagged (value: 410.8866991398514).
Transaction 466 at 2026-11-02T10:00:00 was flagged (value: 511.0956096068043).
Transaction 505 at 2026-11-02T01:00:00 was flagged (value: 548.7359803190384).
Transaction 541 at 2026-11-02T13:00:00 was flagged (value: 483.1203213297855).
Transaction 586 at 2026-11-02T10:00:00 was flagged (value: 555.5379347633219).
Transaction 890 at 2026-11-02T02:00:00 was flagged (value: 513.808715313363).
```

## Tests

``` bash
python -m pytest -v
```

## Limitations

The data is synthetic and the z-score is affected by the outliers themselves