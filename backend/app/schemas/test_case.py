from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime


class TestCaseCreate(BaseModel):
    name : str = Field(min_length=1, max_length=255)
    category : str
    document_id : int | None = None
    user_query : str = Field(min_length=1)
    expected_behavior : str = Field(min_length=1)



class TestCaseGenerateRequest(BaseModel):
    category : str
    count : int = Field(min=1, max=10)



class TestCaseResponse(BaseModel):
    id: int
    name: str
    category: str
    document_id: int | None = None
    user_query: str
    expected_behavior: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
