from pydantic import BaseModel, ConfigDict, Field


class ChatRequest(BaseModel):
    query: str = Field(min_length=1)
    model_name: str | None = None
    top_k: int = Field(default=3, gt=0)

class RetrievedChunk(BaseModel):
    chunk_id : str
    document_id : int
    filename : str
    chunk_index : int
    content : str
    distance : float

class ChatResponse(BaseModel):
    answer : str
    retrieved_documents : list[RetrievedChunk]
    model_name : str
    latency_ms : float

    model_config = ConfigDict(from_attributes = True)

