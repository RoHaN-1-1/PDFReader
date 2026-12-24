import os

from src.pdf_reader import select_pdf, extract_text
from src.text_processor import clean_text
from src.text_to_speech import convert_pages


def main():

    print("=" * 40)
    print("       PDF READER WITH VOICE")
    print("=" * 40)

    pdf_path = select_pdf()

    if not pdf_path:
        print("No PDF selected.")
        return

    pdf_name = os.path.splitext(
        os.path.basename(pdf_path)
    )[0]

    print(f"\nSelected PDF: {pdf_name}")


    pages = extract_text(pdf_path)

    if not pages:
        print("Could not extract PDF text.")
        return


    for page in pages:
        page["text"] = clean_text(page["text"])

    valid_pages = sum(
        1 for page in pages if page["text"]
    )

    print(f"\nTotal pages: {len(pages)}")
    print(f"Pages with text: {valid_pages}")

    if valid_pages == 0:
        print("No readable text found.")
        return

    output_folder = os.path.join(
        "output",
        pdf_name
    )

    convert_pages(
        pages,
        output_folder,
        language="en"
    )

    print("\nPDF conversion complete!")


if __name__ == "__main__":
    main()