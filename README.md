# Domain-Specific RAG Chatbot for PDF Question Answering

## 1. Project Description
This project is a Domain-Specific Retrieval-Augmented Generation (RAG) chatbot that allows users to upload PDF documents and ask questions based on their content. It retrieves relevant information from uploaded documents and generates accurate, context-based answers.

## 2. Features
- Upload PDF documents.
- Extract text from PDF pages.
- Split text into smaller chunks.
- Generate text embeddings.
- Store and retrieve vectors using Qdrant.
- Generate answers using Groq LLM.
- Display document names and page numbers as sources.
- Refuse to answer when information is not available in uploaded documents.

## 3. Technologies Used
- Python 3.15.2
- Streamlit
- Sentence Transformers
- all-MiniLM-L6-v2
- Qdrant
- Groq API
- pypdf
- python-dotenv

## 4. Project Structure
```text
DOMAIN_RAG_CHATBOT/
├── app.py
├── document_loader.py
├── vector_store.py
├── rag_pipeline.py
├── prompt.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
├── documents/
├── vector_store/
└── tests/
    └── test_questions.csv
```

## 5. Installation and Execution

1. Clone or download the project.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file and add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key
```

6. Run the application:

```bash
streamlit run app.py
```

7. Open the local URL displayed in the terminal.

## 6. How to Use
1. Upload one or more PDF documents.
2. Click Process Documents.
3. Wait until document processing is completed.
4. Enter a question related to the uploaded PDFs.
5. View the generated answer and its source pages.

## 7. Testing
The application is tested using 15 test cases, covering PDF content questions, RAG concepts, retrieval, and questions whose answers are not available in the uploaded documents.

## 8. Expected Outcome
The chatbot provides answers based on uploaded PDF content and displays source document names and page numbers. If the requested information is unavailable, it informs the user instead of inventing an answer.

## 9. Security
- API keys are stored in environment variables.
- Uploaded files are restricted to PDF format.
- A maximum upload size of 20 MB is enforced.
- Answers are restricted to retrieved document context.

## 10. Conclusion
The project demonstrates how Retrieval-Augmented Generation can be used to build a document-based question-answering system that retrieves relevant information and generates context-grounded responses.