invoices = ["INV-001", "INV-002", "INV-003"]
amounts = [12500, 8000, 23000]


print(invoices[0])
print(invoices[-1])
invoices.append("INV-004")
amounts.append(15000)
print(f"No.Of Invoices {len(invoices)}")

for i in amounts:
    print(i)

total = 0

for i in amounts:
    total += i

print(total)

for i, j in enumerate(invoices, 1):
    print(f"{i}. {j}")