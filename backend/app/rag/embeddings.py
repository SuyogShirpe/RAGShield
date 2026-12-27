from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def text_embedding(text) -> list[float]:

    embedding = model.encode(text, normalize_embeddings=True)

    return embedding.tolist()




def texts_embedding(texts: list[str]) -> list[list[float]]:

    embeddings = model.encode(texts, normalize_embeddings=True)
    
    return embeddings.tolist()




