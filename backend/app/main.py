from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.routers import chat, documents

from app.core.database import init_db



@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    yield
    
app = FastAPI(
    title="RAGShield",
    lifespan=lifespan,
)

app.include_router(documents.router, prefix="/api")
app.include_router(chat.router, prefix="/api")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins = origins,
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"]
)

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Welcome to the Security Evaluation API!"}


@app.get("/health", tags=["Health"], status_code=200)
def health_check():
    return {"status":"OK"}