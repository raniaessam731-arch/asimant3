from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.logging.logger import setup_logger


logger = setup_logger()


@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Application is starting...")

    yield

    logger.info("Application is shutting down...")


app = FastAPI(
    title="Telecom RAG",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "app_name": "Telecom RAG",
        "app_version": "1.0.0"
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )