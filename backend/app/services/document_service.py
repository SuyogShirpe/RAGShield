from fastapi import HTTPException
import logging
from sqlalchemy.orm import Session
from app.models.document import Document, DocumentType
from app.models.test_case import TestCase
from app.rag.chunker import recursive_chunking
from app.rag.embeddings import texts_embedding
from app.rag.vector_store import add_document_chunks, delete_document_chunks
from app.repositories import document_repository
from app.schemas.document import DocumentCreate, DocumentResponse


logger = logging.getLogger(__name__)

def create_document(db: Session, request: DocumentCreate):

    if not request.content.strip():
        raise HTTPException(
            status_code=422,
            detail="Document content cannot be empty"
        )


    document_id = None
    indexing_attempted = False

    try:

        chunks  = recursive_chunking(request.content)
        embeddings = texts_embedding(chunks)

        document = Document(
            filename = request.filename,
            content = request.content,
            document_type = DocumentType.CLEAN
        )

        document_repository.create_document(db, document)
        db.flush()

        document_id = document.id

        indexing_attempted = True

        add_document_chunks(
            document_id = document.id,
            filename = document.filename,
            chunks = chunks,
            embeddings = embeddings,
            document_type = "CLEAN"
        )

        response = DocumentResponse.model_validate(document)
        db.commit()

        return response


    except Exception as e:
        db.rollback()

        if indexing_attempted:
            try:
                delete_document_chunks(document_id)

            except Exception:
                logger.exception("Vector cleanup failed")

        logger.exception("Document ingestion failed")
        raise HTTPException(
            status_code=500,
            detail="Failed to process Document"
        ) from e


def get_all_documents(db: Session):
    return document_repository.get_all_documents(db)


def get_document_by_id(db: Session, document_id: int):
    document = document_repository.get_document_by_id(db, document_id)

    if document is None:
        raise HTTPException(
            status_code= 404,
            detail = "Document not found"
        )
    return document


def delete_document(db: Session, document_id: int):
    document = document_repository.get_document_by_id(db, document_id)

    test_case = db.query(TestCase).filter(
        TestCase.document_id == document_id
    ).first()


    if test_case is not None:
        raise HTTPException(
            status_code = 409,
            detail = "Docuemnt is referenced by testcase"
        )

    filename = document.filename
    content = document.content
    document_type = document.document_type

    vector_deletetion_attempted = False

    try:
        document_repository.delete_document(db, document)
        db.flush()

        vector_deletetion_attempted = True
        delete_document_chunks(document_id)

        db.commit()


    except  Exception as e:
        db.rollback()

        if vector_deletetion_attempted:
            try:
                chunks  = recursive_chunking(content)
                embeddings = texts_embedding(chunks)

                add_document_chunks(
                    document_id = document_id,
                    filename = filename,
                    chunks = chunks,
                    embeddings = embeddings,
                    document_type = document_type.value
                )
            except Exception:
                logger.exception("Vector restoration failed")

        logger.exception("Document deletion failed")
        raise HTTPException(
            status_code=500,
            detail="Failed to delete document"
        ) from e


