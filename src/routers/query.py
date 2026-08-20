from fastapi import APIRouter, HTTPException
from src.models.schemas import QueryRequest, QueryResponse
from src.services.rag_service import RAGService

router = APIRouter(prefix="/api/v1", tags=["RAG Query"])
rag_service = RAGService()

@router.post("/query", response_model=QueryResponse)
async def query_rag(request: QueryRequest):
    try:
        result = rag_service.answer_query(request.query)
        return QueryResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))