
import os
from groq import Groq
from vector_store import search_documents
from prompt import SYSTEM_PROMPT


def generate_answer(question):
    results = search_documents(question, top_k=4)

    if not results:
        return {
            "answer": "I could not find this information in the uploaded documents.",
            "sources": []
        }

    # Reject weak matches (threshold needs testing on your PDFs)
    if max(result["score"] for result in results) < 0.35:
        return {
            "answer": "I could not find this information in the uploaded documents.",
            "sources": []
        }

    context_parts = []

    for result in results:
        context_parts.append(
            f"Source: {result['source']}\n"
            f"Page: {result['page']}\n"
            f"Content: {result['text']}"
        )

    context = "\n\n".join(context_parts)

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("Groq API key is missing.")

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
model="openai/gpt-oss-120b",        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": (
                    f"Document context:\n{context}\n\n"
                    f"Question: {question}\n\n"
                    "Answer only from the supplied context."
                )
            }
        ],
        temperature=0.1
    )

    answer = response.choices[0].message.content

    sources = [
        {
            "document": result["source"],
            "page": result["page"]
        }
        for result in results
    ]

    return {
        "answer": answer,
        "sources": sources
    }
