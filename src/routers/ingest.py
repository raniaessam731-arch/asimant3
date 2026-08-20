from fastapi import APIRouter, HTTPException, UploadFile, File
from src.models.schemas import IngestResponse
from src.services.document_service import DocumentService

router = APIRouter(prefix="/api/v1", tags=["Ingestion"])
doc_service = DocumentService()

@router.post("/ingest", response_model=IngestResponse)
async def ingest_file(file: UploadFile = File(...)):
    try:
        chunks_count = await doc_service.process_and_store_file(file)
        return IngestResponse(
            message="Document successfully processed and indexed.",
            filename=file.filename,
            chunks_stored=chunks_count
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))