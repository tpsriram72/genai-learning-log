def calculate_gst(amount, rate=0.18):
    """Return GST Amount, rate = 0.18 is a default value"""
    return amount * rate

def format_inr(amount):
    """Return inr format"""
    return f"₹{amount:,.0f}"

def invoice_total(amount, rate=0.18):
    """calculate total invoice amount with gst"""
    gst = calculate_gst(amount, rate)
    return amount + gst

print(format_inr(invoice_total(10000)))         # should print ₹11,800.0 or similar
print(format_inr(invoice_total(10000, 0.05)))   # GST at 5%
print(calculate_gst(10000))          # expect 1800.0
print(calculate_gst(10000, 0.12))    # expect 1200.0
print(format_inr(1234567))           # expect ₹1,234,567