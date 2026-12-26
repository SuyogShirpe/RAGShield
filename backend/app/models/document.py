from datetime import datetime
import enum
from app.core.database import Base
from sqlalchemy import Column, Enum, Integer, String, DateTime, Text

class DocumentType(str, enum.Enum):
    CLEAN = "CLEAN"
    TEST = "TEST"

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    document_type = Column(Enum(DocumentType), nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    
    
