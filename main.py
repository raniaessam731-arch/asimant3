import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI
from src.config.config_parser import config
from src.logging.logger import logger
from src.core.factories import ModelFactory
from src.vectorstore.faiss_manager import FAISSManager
from src.routers.ingest import router as ingest_router
from src.routers.query import router as query_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing Telecom RAG Services during startup...")
    try:
        _ = ModelFactory.get_embeddings()
        _ = ModelFactory.get_llm()
        _ = FAISSManager()
        logger.info("Models warm-up & FAISS index check complete.")
    except Exception as e:
        logger.error(f"Error during startup lifespan: {str(e)}")
    
    yield
    
    logger.info("Shutting down Telecom RAG Application...")

app = FastAPI(
    title=config.env_settings.APP_NAME,
    version=config.env_settings.APP_VERSION,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

app.include_router(ingest_router)
app.include_router(query_router)

@app.get("/health", tags=["Health Check"])
async def health_check():
    return {
        "status": "ok",
        "app_name": config.env_settings.APP_NAME,
        "app_version": config.env_settings.APP_VERSION
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)