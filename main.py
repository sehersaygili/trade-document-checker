from extract import Invoice, PackingList, extract_data
from read_pdf import read_pdf

def normalize_name(name):
    return name.lower().replace(".", "").replace(",", "").strip()

def check_documents(invoice, packing_list):
    errors = []

    if normalize_name(invoice["buyer"]) != normalize_name(packing_list["buyer"]):        
        errors.append("Buyer name does not match")

    if invoice["quantity"] != packing_list["quantity"]:
        errors.append(f"Quantity mismatch: invoice {invoice['quantity']}, packing list {packing_list['quantity']}")

    expected_total = invoice["quantity"] * invoice["unit_price"]
    if invoice["total"] != expected_total:
        errors.append(f"Wrong total: expected {expected_total}, found {invoice['total']}")

    return errors


if __name__ == "__main__":
    invoice = extract_data(read_pdf("invoice.pdf"), Invoice)
    packing_list = extract_data(read_pdf("packing_list.pdf"), PackingList)

    results = check_documents(invoice, packing_list)

    if results:
        for error in results:
            print("ERROR:", error)
    else:
        print("Documents match")
