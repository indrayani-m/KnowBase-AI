
from pathlib import Path

from src.document_loader import load_pdf
from src.text_splitter import split_documents


folder = Path("data/sample_docs")

all_documents = []

for pdf_path in folder.glob("*.pdf"):

    with open(pdf_path, "rb") as file:
        file_bytes = file.read()

    documents = load_pdf(file_bytes, pdf_path.name)

    all_documents.extend(documents)


chunks = split_documents(all_documents)

print("\n===== KNOWBASE AI: INGESTION TEST =====")

print("Total pages extracted:", len(all_documents))
print("Total chunks generated:", len(chunks))

for i, chunk in enumerate(chunks[:5]):

    print(f"\nChunk {i + 1}")
    print("Source:", chunk.metadata["source"])
    print("Page:", chunk.metadata["page"])
    print("Content:", chunk.page_content[:150])

print("\n===== TEST COMPLETED =====")
