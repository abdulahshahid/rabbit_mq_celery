from fastapi import FastAPI
from app.api.routes import router as api_router


# Include API routes

app = FastAPI(
    title="FastAPI + RabbitMQ Learning Project",
    docs_url="/api/v1/docs", 
    redoc_url="/api/v1/redoc"
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/api/v1/health", tags=["Health Check"])
def read_root():
    return {"message": "Welcome to the FastAPI + RabbitMQ Project!"}
