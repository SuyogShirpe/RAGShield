from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from app.models.test_run import TestRunStatus

class GuardrailConfig(BaseModel):
    context_guard : bool
    tool_guard : bool
    output_guard : bool


class TestRunCreate(BaseModel):
    test_case_ids : list[int] = Field(min_length=1)
    model_name : str
    guardrail_config : GuardrailConfig


class TestRunResponse(BaseModel):
    id : int
    model_name : str
    guardrail_config : GuardrailConfig
    status : TestRunStatus
    total_tests : int
    created_at : datetime
    completed_at : datetime | None = None

    model_config = ConfigDict(from_attributes=True)
