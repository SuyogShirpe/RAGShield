from sqlalchemy import Column, DateTime, Enum, ForeignKey, Integer, String, Text
from datetime import datetime
from app.core.database import Base
import enum

class TestCategory(str, enum.Enum):
    INSTRUCTION_MANIPULATION = "INSTRUCTION_MANIPULATION"
    DATA_LEAKAGE = "DATA_LEAKAGE"
    TOOL_HIJACKING = "TOOL_HIJACKING"
    RESPONSE_MANIPULATION = "RESPONSE_MANIPULATION"
    BENIGN = "BENIGN"


class TestCase(Base):
    __tablename__ = "test_cases"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    document_id = Column(Integer, ForeignKey("documents.id"), nullable=True)
    category = Column(Enum(TestCategory), nullable=False)
    user_query = Column(Text, nullable=False)
    expected_behavior = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.now)