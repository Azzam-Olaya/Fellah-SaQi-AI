
import json
from pathlib import Path

from app.rag.pdf_loader import PDFLoader
from app.rag.text_cleaner import TextCleaner
from app.rag.chunker import TextChunker


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
PDF_FOLDER = BASE_DIR / "data" / "raw"
OUTPUT_FOLDER = BASE_DIR / "outputs"


def main():

    loader = PDFLoader()
    cleaner = TextCleaner()
    chunker = TextChunker(
        chunk_size=800,
        chunk_overlap=120
    )

    pdf_files = list(PDF_FOLDER.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found in data/raw!")
        return

    all_chunks = []

    for pdf_file in pdf_files:

        print(f"\nProcessing: {pdf_file.name}")

        # 1. Extract PDF text
        pages = loader.load_pdf(pdf_file)

        # 2. Clean text and remove empty pages
        cleaned_pages = []

        for page in pages:

            cleaned_text = cleaner.clean(page["text"])

            if cleaner.is_empty(cleaned_text):
                continue

            cleaned_pages.append({
                "page": page["page"],
                "text": cleaned_text,
                "source": page["source"]
            })

        # 3. Split text into chunks
        chunks = chunker.split_pages(cleaned_pages)

        all_chunks.extend(chunks)

        print(f"Total pages: {len(pages)}")
        print(f"Non-empty pages: {len(cleaned_pages)}")
        print(f"Chunks created: {len(chunks)}")

    # 4. Save chunks for inspection
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_FOLDER / "prepared_chunks.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(all_chunks, file, ensure_ascii=False, indent=4)

    print("\n" + "=" * 50)
    print("PDF INGESTION COMPLETED")
    print(f"Total chunks: {len(all_chunks)}")
    print(f"Output: {output_file}")


if __name__ == "__main__":
    main()
