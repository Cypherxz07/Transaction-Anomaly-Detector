from src.models import Transaction, Wallet

def test_total_value():
    wallet = Wallet("0xabc")
    wallet.add_transaction(Transaction(1, "2026-11-02T10:00:00", "0xabc", "0xdef", 10))
    wallet.add_transaction(Transaction(2, "2026-11-02T11:00:00", "0xabc", "0xghi", 15))
    assert wallet.total_value() == 25

def test_empty_wallet():
    wallet = Wallet("0xabc")
    assert wallet.total_value() == 0

def test_wallets_do_not_share_transactions():
    wallet_a = Wallet("0xabc")
    wallet_b = Wallet("0xdef")
    wallet_a.add_transaction(Transaction(1, "2026-11-02T10:00:00", "0xabc", "0xdef", 10))
    assert wallet_b.transactions == []
