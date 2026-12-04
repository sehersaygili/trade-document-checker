import pdfplumber


def read_pdf(filename):
    with pdfplumber.open(filename) as pdf:
        pages = [page.extract_text() or "" for page in pdf.pages]
    return "\n".join(pages)


print(read_pdf("invoice.pdf"))
print("---")
print(read_pdf("packing_list.pdf"))