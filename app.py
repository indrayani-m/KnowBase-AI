import streamlit as st

from src.document_loader import load_pdf
from src.text_splitter import split_documents
from src.vector_store import create_vector_store, retrieve_documents
from src.rag_chain import generate_answer


# Page configuration
st.set_page_config(
    page_title="KnowBase AI",
    page_icon="📚",
    layout="wide"
)

# Initialize session state
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "messages" not in st.session_state:
    st.session_state.messages = []


# Application header
st.title("📚 KnowBase AI")
st.caption("Your AI-powered enterprise knowledge assistant")

st.write(
    "Upload organizational documents and ask questions. "
    "KnowBase AI retrieves relevant information and provides "
    "answers with source references."
)


# PDF upload section
st.subheader("1. Upload Documents")

uploaded_files = st.file_uploader(
    "Upload PDF files",
    type=["pdf"],
    accept_multiple_files=True
)


# Process uploaded documents
if st.button("Process Documents", type="primary"):

    if not uploaded_files:
        st.warning("Please upload at least one PDF document.")

    else:
        documents = []

        with st.spinner("Reading and processing documents..."):

            for uploaded_file in uploaded_files:

                pdf_documents = load_pdf(
                    uploaded_file.getvalue(),
                    uploaded_file.name
                )

                documents.extend(pdf_documents)

            if not documents:
                st.error(
                    "No readable text was found. "
                    "Please upload text-based PDFs."
                )

            else:
                chunks = split_documents(documents)

                st.session_state.vector_store = (
                    create_vector_store(chunks)
                )

                st.session_state.messages = []

                st.success("Documents processed successfully!")

                st.info(
                    f"Documents: {len(uploaded_files)} | "
                    f"Pages extracted: {len(documents)} | "
                    f"Chunks generated: {len(chunks)}"
                )


# Chat section
st.divider()
st.subheader("2. Ask KnowBase AI")

if st.session_state.vector_store is None:

    st.info("Upload and process your PDFs to start asking questions.")

else:

    # Display conversation history
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("sources"):
                with st.expander("View Sources"):
                    for source in message["sources"]:
                        st.write(
                            f"📄 {source['source']} — "
                            f"Page {source['page']}"
                        )

    # Chat input
    question = st.chat_input("Ask a question about your documents...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Searching documents and generating answer..."):

                retrieved_chunks = retrieve_documents(
                    question,
                    st.session_state.vector_store,
                    top_k=10
                )

                answer, cited_sources = generate_answer(
                    question,
                    retrieved_chunks
                )

            st.markdown(answer)

            if cited_sources:
                with st.expander("View Sources"):
                    for source in cited_sources:
                        st.write(
                            f"📄 {source['source']} — "
                            f"Page {source['page']}"
                        )

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": cited_sources
            })


# Sidebar
with st.sidebar:

    st.title("KnowBase AI")

    st.markdown("### Features")
    st.write("• Multiple PDF uploads")
    st.write("• Semantic document search")
    st.write("• Context-aware AI answers")
    st.write("• Page-level source citations")
    st.write("• Conversation history")

    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.rerun()
