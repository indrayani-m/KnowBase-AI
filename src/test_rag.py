
from src.document_loader import load_pdf
from src.text_splitter import split_documents
from src.vector_store import create_vector_store, retrieve_documents
from src.rag_chain import generate_answer

import os

# Load sample PDFs
folder = "data/sample_docs"

documents = []

for filename in os.listdir(folder):
    if filename.lower().endswith(".pdf"):
        path = os.path.join(folder, filename)

        with open(path, "rb") as file:
            documents.extend(
                load_pdf(file.read(), filename)
            )

print("Documents loaded:", len(documents))

# Split documents into chunks
chunks = split_documents(documents)
print("\nCHECKING PAGE 1 CHUNKS:")

for i, chunk in enumerate(chunks, 1):
    if chunk.metadata.get("page") == 1:
        print(f"\n--- PAGE 1 CHUNK {i} ---")
        print(chunk.page_content)
print("Chunks generated:", len(chunks))

# Create FAISS vector store
vector_store = create_vector_store(chunks)

print("FAISS vector store created!")

# Ask a question
question = input("\nAsk KnowBase AI a question: ")

# Retrieve relevant chunks
retrieved_chunks = retrieve_documents(
    question,
    vector_store,
    top_k=10
)
print("\nRETRIEVED DOCUMENT CONTENT:")

for i, chunk in enumerate(retrieved_chunks, 1):
    print(f"\n--- RESULT {i} ---")
    print("Source:", chunk["source"])
    print("Page:", chunk["page"])
    print("Content:", chunk["content"][:1000])
# Generate answer using Gemini
# Debug: inspect retrieved content
print("\nRETRIEVED DOCUMENT CONTENT:")

for i, chunk in enumerate(retrieved_chunks, 1):
    print(f"\n--- RESULT {i} ---")
    print("Source:", chunk["source"])
    print("Page:", chunk["page"])
    print("Score:", chunk["score"])
    print("Content:", chunk["content"][:1200])

# Generate answer using Gemini
answer, cited_sources = generate_answer(
    question,
    retrieved_chunks
)

print("\nKNOWBASE AI ANSWER:")
print(answer)

print("\nCITED SOURCES:")

for source in cited_sources:
    print(f"- {source['source']}, Page {source['page']}")

# Display source references
print("\nSOURCES:")

for chunk in retrieved_chunks:
    print(f"- {chunk['source']}, Page {chunk['page']}")
