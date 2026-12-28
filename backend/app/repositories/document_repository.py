from sqlalchemy.orm import session
from app.models.document import Document

def create_document(db : session, document: Document):
    db.add(document)
    db.commit()

    db.refresh(document)


def get_all_documents(db : session):
    return db.query(Document).all()


def get_document_by_id(db: session, document_id : int):
    return db.query(Document).filter(Document.id == document_id).first()


def delete_document(db : session, document: Document):
    db.delete(document)
    db.commit()