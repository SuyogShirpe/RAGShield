from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine
from app.core.config import db_url


Base = declarative_base()
engine = create_engine(db_url)

@event.listens_for(Engine, "connect")
def enable_sqlite_foreign_keys(dbapi_connection, _connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

    
sessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)



def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    from app.models import document
    from app.models import test_case
    from app.models import test_run
    from app.models import test_result

    Base.metadata.create_all(bind=engine)



