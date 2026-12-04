from fpdf import FPDF


def create_pdf(filename, lines):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    for line in lines:
        pdf.cell(0, 10, line, new_x="LMARGIN", new_y="NEXT")
    pdf.output(filename)


create_pdf("invoice.pdf", [
    "COMMERCIAL INVOICE",
    "Buyer: ABC Ltd",
    "Product: Cotton T-shirt",
    "Quantity: 500",
    "Unit price: 25 USD",
    "Total: 13000 USD",
])

create_pdf("packing_list.pdf", [
    "PACKING LIST",
    "Buyer: ABC Ltd",
    "Product: Cotton T-shirt",
    "Quantity: 450",
])

print("Sample PDFs created")