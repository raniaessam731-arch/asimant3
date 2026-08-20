from pydantic import BaseModel, Field
from typing import List, Optional

class IngestResponse(BaseModel):
    message: str
    filename: str
    chunks_stored: int

class QueryRequest(BaseModel):
    query: str = Field(..., description="The user question related to telecom documentation.")

class QueryResponse(BaseModel):
    query: str
    answer: str
    sources: Optional[List[str]] = None