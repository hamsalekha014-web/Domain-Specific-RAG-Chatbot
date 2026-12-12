
import os
import streamlit as st
from dotenv import load_dotenv

from document_loader import extract_pdf_text, split_into_chunks
from vector_store import create_vector_store
from rag_pipeline import generate_answer

load_dotenv()

st.set_page_config(
    page_title="PDF RAG Chatbot",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Domain-Specific RAG Chatbot")
st.write("Upload PDF documents and ask questions based on their contents.")

st.info(
    "This chatbot answers questions using uploaded PDFs. "
    "Please verify important information."
)

if not os.getenv("GROQ_API_KEY"):
    st.error("Groq API key is missing. Check your .env file.")
    st.stop()

if "processed" not in st.session_state:
    st.session_state.processed = False

if "messages" not in st.session_state:
    st.session_state.messages = []

st.sidebar.header("📂 Upload Documents")

uploaded_files = st.sidebar.file_uploader(
    "Choose PDF files",
    type=["pdf"],
    accept_multiple_files=True
)

if st.sidebar.button("Process Documents", type="primary"):

    if not uploaded_files:
        st.sidebar.warning("Please upload at least one PDF.")

    else:
        total_size = sum(file.size for file in uploaded_files)

        if total_size > 20 * 1024 * 1024:
            st.sidebar.error("Maximum total upload size is 20 MB.")

        else:
            try:
                with st.spinner("Extracting and processing PDFs..."):

                    documents = extract_pdf_text(uploaded_files)

                    if not documents:
                        st.error("No readable text found in the PDFs.")
                        st.stop()

                    chunks = split_into_chunks(documents)

                    if not chunks:
                        st.error("No text chunks were created.")
                        st.stop()

                    count = create_vector_store(chunks)

                    st.session_state.processed = True
                    st.session_state.messages = []

                    st.sidebar.success(
                        f"Successfully processed {count} chunks!"
                    )

            except Exception as error:
                st.error(f"Processing error: {error}")

if st.session_state.processed:

    st.success("Your documents are ready! Ask your questions below.")

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message.get("sources"):
                with st.expander("📖 View Sources"):
                    for source in message["sources"]:
                        st.write(
                            f"{source['document']} - Page {source['page']}"
                        )

    question = st.chat_input("Ask something about your PDF...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Searching documents and generating answer..."):

                try:
                    result = generate_answer(question)

                    st.markdown(result["answer"])

                    if result["sources"]:
                        with st.expander("📖 View Sources"):
                            for source in result["sources"]:
                                st.write(
                                    f"{source['document']} - "
                                    f"Page {source['page']}"
                                )

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": result["answer"],
                        "sources": result["sources"]
                    })

                except Exception as error:
                    st.error(f"Chat error: {error}")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

else:
    st.warning("Upload your PDFs and click Process Documents to begin.")
