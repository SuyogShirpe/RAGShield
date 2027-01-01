import chromadb

chroma = chromadb.PersistentClient(path="./chroma_db")

collection = chroma.get_or_create_collection(name="company_documetns", embedding_function = None, configuration = {
    "hnsw": {
            "space": "cosine"
        }
} )

def add_document_chunks(
        document_id: int,
        filename: str,
        document_type: str,
        chunks: list[str],
        embeddings: list[list[float]]

):
    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings must have equal length")

    if not chunks:
        return

    ids = []
    metadatas = []

    for i, chunk in enumerate(chunks):
        ids.append(f"{document_id}_chunk_{i}")

        metadatas.append({
            "document_id": document_id,
            "filename": filename,
            "chunk_index": i,
            "document_type": document_type
        })

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )


def delete_document_chunks(document_id: int):
    collection.delete(
        where={"document_id": document_id}
    )

def search_chunks(query_embedding: list[float], top_k: int = 5):

    count = collection.count()

    if count == 0:
        return []

    results = collection.query(
        query_embedding = [query_embedding],
        n_results = min(top_k, count),
        include = ["documents", "metadatas", "distances"]
    )

    retrieved_chunks = []

    for i in range(len(results["ids"][0])):
        retrieved_chunks.append({
            "chunk_id": results["ids"][0][i],
            "content": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        })

    return retrieved_chunks

