from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from typing import List
from src.database import get_db, init_db, Document, ResearchData
from sqlalchemy.orm import Session

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Research Intelligence Platform",
    version="0.1.0",
    description="AI-powered document processing for institutional research"
)

class HealthResponse(BaseModel):
    status: str
    version: str
    python_version: str

@app.get("/")
async def root():
    return {"message": "Research Intelligence Platform API", "version": "0.1.0"}

@app.get("/health", response_model=HealthResponse)
async def health_check():
    import sys
    return HealthResponse(
        status="healthy",
        version="0.1.0",
        python_version=f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    )

@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    init_db()

@app.get("/api/v1/status")
async def api_status(db: Session = Depends(get_db)):
    try:
        # Test database connection
        from sqlalchemy import text
        db.execute(text("SELECT 1"))
        db_status = True
    except Exception as e:
        print(f"Database error: {e}")
        db_status = False
    
    return {
        "api_version": "v1",
        "status": "operational",
        "features": {
            "document_processing": False,  # Will be enabled in Sprint 3
            "ai_extraction": False,        # Will be enabled in Sprint 3
            "database": db_status          # Now enabled!
        }
    }

# Document endpoints (basic CRUD for Sprint 2)
@app.post("/api/v1/documents")
async def create_document(document: dict, db: Session = Depends(get_db)):
    """Create a new document entry"""
    db_document = Document(**document)
    db.add(db_document)
    db.commit()
    db.refresh(db_document)
    return {"id": db_document.id, "message": "Document created successfully"}

@app.get("/api/v1/documents")
async def list_documents(db: Session = Depends(get_db)):
    """List all documents"""
    documents = db.query(Document).all()
    return [{"id": doc.id, "filename": doc.filename, "status": doc.status} for doc in documents]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)