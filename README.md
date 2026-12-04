# trade-document-checker

Compares a commercial invoice with a packing list and flags mismatches.

## Problem
Checking trade documents by hand is slow and errors can be missed.

## How it works
1. `read_pdf.py` extracts text from the PDFs (pdfplumber)
2. `extract.py` turns the text into structured data (Gemini API)
3. `main.py` checks buyer name, quantity and invoice total in Python

## Run
    pip install -r requirements.txt
    python3 main.py

Add `GEMINI_API_KEY=your_key` to a `.env` file first.

## Example output
    ERROR: Quantity mismatch: invoice 500, packing list 450
    ERROR: Wrong total: expected 12500.0, found 13000.0

## Limitations
- One product per document
- Text-based PDFs only (no OCR)
- Name matching ignores only case, dots and commas
- Tested only with sample documents
- AI extraction can be wrong, so results need human review

Built with help from an AI assistant.
