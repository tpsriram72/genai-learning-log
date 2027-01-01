import json

invoices = [
    {"invoice_no": "INV-001", "vendor": "Acme", "amount": 12500},
    {"invoice_no": "INV-002", "vendor": "Zen Ltd", "amount": 45000},
    {"invoice_no": "INV-003", "vendor": "DVL", "amount": 65000}
]


# write to file
with open("invoices.json", "w", encoding="utf-8") as file:
    json.dump(invoices, file, indent=2, ensure_ascii=False)
    
# Read from a file
with open("invoices.json","r", encoding="utf-8") as file:
    loaded = json.load(file)
    
total = 0
for inv in loaded:
    amount = inv["amount"]
    total += amount
print(f"Total Of ALL Amounts: {total}")

loaded.append({"invoice_no": "INV-004", "vendor": "GIC", "amount": 10000})

# 3. SAVE  (the step that was missing)
with open("invoices.json", "w", encoding="utf-8") as file:
    json.dump(loaded, file, indent=2, ensure_ascii=False)
    

print(len(loaded))