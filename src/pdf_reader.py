import pymupdf
from tkinter import Tk, filedialog


def select_pdf():
    """Open a file picker to select a PDF."""

    root = Tk()
    root.withdraw()

    pdf_path = filedialog.askopenfilename(
        title="Select PDF Document",
        filetypes=[("PDF Files", "*.pdf")]
    )

    root.destroy()

    return pdf_path


def extract_text(pdf_path):
    """Extract text from every page of a PDF."""

    pages = []

    try:
        document = pymupdf.open(pdf_path)

        print("\nExtracting text...")

        for page_number, page in enumerate(document):
            text = page.get_text("text")

            pages.append({
                "page": page_number + 1,
                "text": text
            })

            print(f"Processed page {page_number + 1}")

        document.close()

    except Exception as error:
        print(f"PDF extraction error: {error}")
        return []

    return pages