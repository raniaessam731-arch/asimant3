from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel
from src.services.rag_service import RAGService
from src.services.document_service import DocumentService

router = APIRouter(prefix="/api/v1/chat", tags=["Chat & RAG"])
rag_service = RAGService()
doc_service = DocumentService()

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    answer: str

@router.post("/upload", status_code=200)
async def upload_document(file: UploadFile = File(...)):
    try:
        chunks_count = await doc_service.process_and_store_file(file)
        return {
            "message": "File processed and indexed successfully",
            "filename": file.filename,
            "chunks_stored": chunks_count
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/query", response_model=QueryResponse)
async def ask_question(request: QueryRequest):
    try:
        answer = rag_service.answer_query(request.query)
        return QueryResponse(answer=answer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))