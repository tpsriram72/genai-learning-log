vendors = ["Acme", "", "Zen Ltd", "Bharat Corp", "Acme"]
amounts = [8000, 5000, 45000, 250000, -300]

rejected = 0

for vendor, amount in zip(vendors, amounts, strict=True):
    if not vendor:
        decision = "Rejected: missing vendor"
    elif amount <= 0:
        decision = "Rejected: invalid amount"
    elif amount < 10000:
        decision = "Auto-approve"
    elif amount <= 100000:
        decision = "Manager approval"
    else:
        decision = "Finance director approval"

    print(f"{vendor or '(blank)'} | {amount:,} | {decision}")
    if decision.startswith("Rejected"):
        rejected += 1

print(f"Rejected invoices: {rejected} of {len(vendors)}")