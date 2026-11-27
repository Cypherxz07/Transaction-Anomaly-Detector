class Transaction:
    def __init__(self, id, timestamp, sender, receiver, value):
        self.id = id
        self.timestamp = timestamp
        self.sender = sender
        self.receiver = receiver
        self.value = value

class Wallet:
    def __init__(self, address, transactions=None):
        self.address = address
        self.transactions = transactions if transactions is not None else []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)

    def total_value(self):
        total = 0
        for transaction in self.transactions:
            total += transaction.value
        return total