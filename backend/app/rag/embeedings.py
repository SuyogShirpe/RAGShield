from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def text_embeeding(text) -> list[float]:

    embeeding = model.encode(text, normalize_embeddings=True)

    return embeeding.tolist()




def texts_embeeding(texts: list[str]) -> list[list[float]]:

    embeedings = model.encode(texts, normalize_embeddings=True)
    
    return embeedings.tolist()




