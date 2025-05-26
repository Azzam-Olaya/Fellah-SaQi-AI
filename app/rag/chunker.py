
from langchain_text_splitters import RecursiveCharacterTextSplitter


class TextChunker:

    def __init__(self, chunk_size=800, chunk_overlap=120):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", ". ", " ", ""]
        )

    def split_pages(self, pages):

        chunks = []

        for page in pages:

            text = page["text"]

            text_chunks = self.splitter.split_text(text)

            for chunk_index, chunk_text in enumerate(text_chunks):

                chunks.append({
                    "text": chunk_text,
                    "metadata": {
                        "source": page["source"],
                        "page": page["page"],
                        "chunk_index": chunk_index
                    }
                })

        return chunks

