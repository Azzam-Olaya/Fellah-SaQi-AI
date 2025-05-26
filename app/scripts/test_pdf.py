from app.rag.pdf_loader import PDFLoader    

loader = PDFLoader()
pdf_files = [
    "data/raw/app/data/raw/4rs-of-irrigation-management.pdf",
    "data/raw/app/data/raw/smallfarm-irr-guide.pdf",
]

for pdf_file in pdf_files : 
    print("\n" + "="*50)
    print(f"Reading : {pdf_file}")
    pages = loader.load_pdf(pdf_file)
    print(f"Number of pages : {len(pages)}")

    for page in pages[:2]:
        print(f"\nPage {page['page']} :")
        print(page['text'][:500])  # Print first 500 characters of the page text