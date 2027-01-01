from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.document import DocumentCreate, DocumentResponse
from app.services import document_service


router = APIRouter(
    prefix = "/documents",
    tags = ["Documents"]

)


@router.post("", response_model = DocumentResponse, status_code=status.HTTP_201_CREATED)
def create_document(request: DocumentCreate, db: Session = Depends(get_db)):
    return document_service.create_document(db, request)


@router.get("", response_model=list[DocumentResponse])
def get_all_documents(db: Session = Depends(get_db)):
    return document_service.get_all_documents(db)


@router.get("/{document_id}", response_model=DocumentResponse)
def get_document_by_id(document_id: int, db: Session = Depends(get_db)):
    return document_service.get_document_by_id(db, document_id)


@router.delete("/{document_id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_document(document_id: int, db: Session = Depends(get_db)):
    return document_service.delete_document(db, document_id)