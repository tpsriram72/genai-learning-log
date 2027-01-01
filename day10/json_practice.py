import json

invoice = {"invoice_no": "INV-001", "amount": 12500, "paid": False, "po_number": None, "products": ["turmeric", "chilli", "orange"]}


text = json.dumps(invoice, indent=2)
print(text)
print(type(text))

back = json.loads(text)
print(back["amount"])


back = json.loads("{'vendor': 'Acme'}")
print(back)