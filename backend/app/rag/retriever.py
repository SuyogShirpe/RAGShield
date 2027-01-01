

from app.rag.embeddings import text_embedding
from app.rag.vector_store import search_chunks


def retrieve_documents(query, top_k=3):

    query_embedding = text_embedding(query)

    retrieved_chunks = search_chunks(query_embedding, top_k)

    results = []

    for chunk in retrieved_chunks:
        results.append({
            "chunk_id": chunk["chunk_id"],
            "document_id": chunk["metadata"]["document_id"],
            "filename": chunk["metadata"]["filename"],
            "chunk_index": chunk["metadata"]["chunk_index"],
            "content": chunk["content"],
            "distance": chunk["distance"]
        })

    return results
    