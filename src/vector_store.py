
from langchain_community.vectorstores import FAISS
from langchain_community.vectorstores.utils import DistanceStrategy

from src.embeddings import get_embedding_model


def create_vector_store(chunks):

    embedding_model = get_embedding_model()

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embedding_model,

        distance_strategy=DistanceStrategy.MAX_INNER_PRODUCT
    )

    return vector_store


def retrieve_documents(query, vector_store, top_k=4):

    results = vector_store.similarity_search_with_score(
        query,
        k=top_k
    )

    retrieved_chunks = []

    for document, score in results:

        retrieved_chunks.append({
            "content": document.page_content,
            "source": document.metadata["source"],
            "page": document.metadata["page"],
            "score": float(score)
        })

    return retrieved_chunks
