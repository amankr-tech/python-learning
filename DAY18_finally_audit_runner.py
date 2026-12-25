def process_transaction(tx_id: str, amount_str: str, balance: float) -> tuple[str,str]:
    print(f"--- Opening {tx_id} (Current Balance: Rs {balance:.2f}) ---")
    success = False
    try:
        amount = float(amount_str.strip())
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if amount <= 0:
            raise ValueError("Insufficient balance.")
    except ValueError as err:
        print(f"[{tx_id}] REJECTED: {err}")
    else:
        balance -= amount
        success = True
        print(f"[{tx_id}] APPROVED: Deducted Rs {amount:.2f}")
    finally:
        print(f"--- Closing {tx_id} | New Balance: Rs {balance:.2f} ---\n")
    return (balance,success)

wallet = 1000.0
approved_count = 0

transactions = [
    ("TX-101", "250.50"),
    ("TX-102", "-40"),
    ("TX-103", "900"),
    ("TX-104", "fifty"),
    ("TX-105", "300"),
]
for tx_id, amt_str in transactions:
    wallet, is_approved = process_transaction(tx_id, amt_str, wallet)
    if is_approved:
        approved_count += 1

print(f"Final Wallet: Rs {wallet:.2f} | Approved: {approved_count}/{len(transactions)}")
