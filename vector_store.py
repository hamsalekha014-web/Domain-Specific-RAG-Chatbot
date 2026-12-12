
from qdrant_client import QdrantClient, models
from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
COLLECTION_NAME = "pdf_documents"

model = SentenceTransformer(MODEL_NAME)

client = QdrantClient(path="vector_store/qdrant_db")


def create_vector_store(chunks):
    if client.collection_exists(COLLECTION_NAME):
        client.delete_collection(COLLECTION_NAME)

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=models.VectorParams(
            size=384,
            distance=models.Distance.COSINE
        )
    )

    points = []

    for i, chunk in enumerate(chunks):
        embedding = model.encode(chunk["text"]).tolist()

        points.append(
            models.PointStruct(
                id=i,
                vector=embedding,
                payload={
                    "text": chunk["text"],
                    "source": chunk["source"],
                    "page": chunk["page"]
                }
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    return len(points)


def search_documents(question, top_k=4):
    if not client.collection_exists(COLLECTION_NAME):
        return []

    embedding = model.encode(question).tolist()

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=embedding,
        limit=top_k
    ).points

    return [
        {
            "text": result.payload["text"],
            "source": result.payload["source"],
            "page": result.payload["page"],
            "score": result.score
        }
        for result in results
    ]
