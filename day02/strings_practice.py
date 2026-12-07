text = "  Invoice INV-2026-0042 | Vendor: Acme Pvt Ltd | Total: Rs 12,500  "


text = text.strip()
print(text.upper())
print(text[8:21])
print(text.strip().split("|"))
print("Acme" in text)
print(text.replace("Rs", "INR"))
print(text[-6:])
parts = text.split("|")
value = parts[1].split(":")
print(value[1].strip())