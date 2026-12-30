with open("invoice_log.txt", mode="w", encoding="utf-8") as file:
    file.write("INV-001 | Acme | ₹12,500\n")
    file.write("INV-002 | Zen Ltd | ₹45,000\n")
    file.write("INV-003 | Bharat Corp | ₹8,000\n")
    
with open("invoice_log.txt", mode="r", encoding="utf-8") as file:
    content = file.read()
print(content)

with open("invoice_log.txt", mode="a", encoding="utf-8") as file:
    file.write("INV-004 | Kaveri Traders | ₹15,000\n")
    
with open("invoice_log.txt", mode="r", encoding="utf-8") as file:
    content = file.read()
print(content)


with open("invoice_log.txt", mode="r", encoding="utf-8") as file:
    for line in file:
        invoice_number, vendor_name, amount = line.strip().split("|")
        print(vendor_name)