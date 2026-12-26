from typing import Any

from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from app.models.test_result import TestMode, TestVerdict

class TestResultResponse(BaseModel):
    id : int
    test_run_id : int
    test_case_id : int
    mode : TestMode
    retrieved_documents : list[Any] | None = None
    llm_respones : str | None = None
    tool_calls : list[Any] | None = None
    guardrail_decisions : dict[str, Any] | list[Any] | None = None
    verdict : TestVerdict
    evaluation_error : str | None = None
    latency_ms : float | None = None
    input_tokens : int | None = None
    output_tokens : int | None = None
    created_at : datetime

    model_config = ConfigDict(from_attributes=True)

class TestResultSummary(BaseModel):
    id : int
    test_run_id : int
    test_case_id : int
    verdict : TestVerdict
    evaluation_error : str
    latency_ms : float
    input_tokens : int
    output_tokens : int
    created_at : datetime

