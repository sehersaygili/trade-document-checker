import pdfplumber


def read_pdf(filename):
    with pdfplumber.open(filename) as pdf:
        pages = [page.extract_text() or "" for page in pdf.pages]
    return "\n".join(pages)


if __name__ == "__main__":
    print(read_pdf("invoice.pdf"))
