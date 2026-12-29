import json
import numpy as np

def generate_transactions(n, n_outliers):
    np.random.seed(42)
    values = np.random.normal(loc=50, scale=10, size=n)

    indices_to_change = np.random.choice(n, size=n_outliers, replace=False)
    values[indices_to_change] = np.random.normal(loc=500, scale=100, size=n_outliers)

    addresses = ["0xabc", "0xdef", "0xghi", "0xjkl"]
    transactions = []
    for i, v in enumerate(values):
        sender = str(np.random.choice(addresses))
        others = [a for a in addresses if a != sender]
        receiver = str(np.random.choice(others))
        transaction = {
            "id": i,
            "timestamp": f"2026-11-02T{i % 24:02d}:00:00",
            "sender": sender,
            "receiver": receiver,
            "value": float(v),
        }
        transactions.append(transaction)

    return transactions, indices_to_change

def save_to_json(transactions, file_path):
    with open (file_path, mode='w') as f:
        json.dump(transactions, f, indent=2)

if __name__ == "__main__":
    transactions, outlier_indices = generate_transactions(1000, 10)
    save_to_json(transactions, "data/transactions.json")
    print(f"Saved {len(transactions)} transactions")
    print("Outlier positions:", sorted(outlier_indices.tolist()))