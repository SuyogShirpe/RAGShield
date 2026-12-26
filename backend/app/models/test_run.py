from sqlalchemy import JSON, Column, DateTime, Enum, Integer, String
from datetime import datetime
from app.core.database import Base
import enum

class TestRunStatus(str, enum.Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

class TestRun(Base):
    __tablename__ = "test_runs"

    id = Column(Integer, primary_key=True, index=True)
    model_name = Column(String(255), nullable=False)
    guardrail_config = Column(JSON, nullable=False)
    status = Column(Enum(TestRunStatus), default=TestRunStatus.PENDING, nullable=False)
    total_tests = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    completed_at = Column(DateTime, nullable=True)

