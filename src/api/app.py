from fastapi import FastAPI
from src.api.schemas import HealthResponse, QueryRequest, QueryResponse
from src.services.rag_service import rag_service


app=FastAPI(
    title="Medical RAG Service",
    description="RAG microservice for medical documentation",
    version="0.1.0"
)

@app.get("/")
async def root():
    return {
        "service":"Medical RAG Service",
        "version": "0.1.0",
        "docs": "/docs"
    }

@app.get("/health", response_model=HealthResponse)
async def health():
    return HealthResponse(
        status="healthy",
        service="Medical RAG Service"
    )

@app.post("/api/v1/query", response_model=QueryResponse)
async def query( request: QueryRequest):
    result = rag_service.query(request.question, request.top_k)
    return QueryResponse(**result)

@app.post("/api/v1/ingest")
async def ingest(texts: list[str]):
    count = rag_service.add_documents(texts)
    return {"message": f"Add {count} parts"}