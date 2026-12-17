
from pathlib import Path

from src.document_loader import load_pdf
from src.text_splitter import split_documents
from src.vector_store import create_vector_store, retrieve_documents


# 1. Load PDFs
folder = Path("data/sample_docs")

all_documents = []

for pdf_path in folder.glob("*.pdf"):

    with open(pdf_path, "rb") as file:
        file_bytes = file.read()

    documents = load_pdf(file_bytes, pdf_path.name)
    all_documents.extend(documents)


# 2. Create chunks
chunks = split_documents(all_documents)


# 3. Generate embeddings and build FAISS
print("\nGenerating embeddings and building FAISS index...")

vector_store = create_vector_store(chunks)


# 4. Ask a test question
query = "Which object detection model and hardware components are used in the proposed assistive navigation system?"

print("\nUSER QUESTION:")
print(query)


# 5. Retrieve relevant chunks
results = retrieve_documents(
    query,
    vector_store,
    top_k=6
)


# 6. Display results
print("\n===== SEMANTIC SEARCH RESULTS =====")

for i, result in enumerate(results):

    print(f"\nResult {i + 1}")

    print("Source:", result["source"])
    print("Page:", result["page"])
    print("Similarity score:", round(result["score"], 4))

    print("Content:")
    print(result["content"][:300])

print("\n===== RETRIEVAL COMPLETED =====")
