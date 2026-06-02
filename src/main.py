from fastapi import FastAPI

app = FastAPI(title="Manual RAG Setup API")


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "manual-rag-setup"}


@app.get("/")
def root():
    return {"message": "FastAPI RAG project is running"}
