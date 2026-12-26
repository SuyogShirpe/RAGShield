from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from app.models.document import DocumentType


class DocumentCreate(BaseModel):
    filename : str = Field(min_length=1, max_length=255)
    content : str = Field(min_length=1)

class DocumentResponse(BaseModel):
    id : int
    filename : str
    content : str
    document_type : DocumentType
    created_at : datetime

    model_config = ConfigDict(from_attributes=True)