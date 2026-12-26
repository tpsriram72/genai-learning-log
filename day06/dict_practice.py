invoices = [
    {"invoice_no": "INV-001", "vendor": "Acme", "amount": 12500},
    {"invoice_no": "INV-002", "vendor": "Zen Ltd", "amount": 45000, "po_number": "PO-77"},
    {"invoice_no": "INV-003", "vendor": "Bharat Corp", "amount": 8000},
]

print(invoices[1].get("vendor"))
for inv in invoices:
    print(f"{inv['invoice_no']} | {inv["vendor"]} | {inv["amount"]}")
    

for inv in invoices:
    print(inv.get("po_number", "Missing PO"))
    inv["paid"] = False

total_amount = 0
for inv in invoices:
    total_amount += inv["amount"]

print(total_amount)

for key, value in invoices[0].items():
    print(f"{key} : {value}")