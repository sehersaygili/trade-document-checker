invoice = {"buyer": "ABC Ltd", "quantity": 500, "unit_price": 25, "total": 13000}
packing_list = {"buyer": "ABC Ltd", "quantity": 450}


def check_documents(invoice, packing_list):
    errors = []

    if invoice["buyer"] != packing_list["buyer"]:
        errors.append("Buyer name does not match")

    if invoice["quantity"] != packing_list["quantity"]:
        errors.append(f"Quantity mismatch: invoice {invoice['quantity']}, packing list {packing_list['quantity']}")

    expected_total = invoice["quantity"] * invoice["unit_price"]
    if invoice["total"] != expected_total:
        errors.append(f"Wrong total: expected {expected_total}, found {invoice['total']}")

    return errors


results = check_documents(invoice, packing_list)

if results:
    for error in results:
        print("ERROR:", error)
else:
    print("Documents match")