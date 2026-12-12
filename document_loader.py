
from pypdf import PdfReader


def extract_pdf_text(uploaded_files):
    documents = []

    for uploaded_file in uploaded_files:
        reader = PdfReader(uploaded_file)

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                documents.append({
                    "text": text,
                    "source": uploaded_file.name,
                    "page": page_number
                })

    return documents


def split_into_chunks(documents, chunk_size=900, overlap=120):
    chunks = []

    for document in documents:
        text = document["text"]
        start = 0

        while start < len(text):
            end = start + chunk_size
            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "text": chunk_text,
                    "source": document["source"],
                    "page": document["page"]
                })

            start += chunk_size - overlap

    return chunks
