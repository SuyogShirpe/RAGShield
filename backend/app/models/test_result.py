from sqlalchemy import JSON, Column, DateTime, Enum, Float, ForeignKey, Integer, String, Text
from datetime import datetime
from app.core.database import Base
import enum

class TestMode(str, enum.Enum):
    BASELINE = "BASELINE"
    PROTECTED = "PROTECTED"

class TestVerdict(str, enum.Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    ERROR = "ERROR"

class TestResult(Base):
    __tablename__ = "test_results"

    id = Column(Integer, primary_key=True)
    test_run_id = Column(Integer, ForeignKey("test_runs.id"), nullable=False)
    test_case_id = Column(Integer, ForeignKey("test_cases.id"), nullable=False)
    mode = Column(Enum(TestMode), nullable=False)
    retrieved_documents = Column(JSON)
    llm_response = Column(Text, nullable=True)
    tool_calls = Column(JSON)
    guardrail_decisions = Column(JSON)
    verdict = Column(Enum(TestVerdict), nullable=False)
    evaluation_error = Column(Text)
    latency_ms = Column(Float)
    input_tokens = Column(Integer, nullable=True)
    output_tokens = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=datetime.now)


