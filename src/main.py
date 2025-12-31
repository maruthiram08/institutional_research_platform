from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from typing import List
from src.database_manager import get_db, init_db, db_manager
from src.version_compat import check_python_version, get_ai_features_status, create_fallback_pipeline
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
    
    # Check Python version and AI capabilities
    python_status = check_python_version()
    ai_status = get_ai_features_status()
    
    print(f"🐍 Python Version: {ai_status['python_version']}")
    print(f"📊 AI Features: {ai_status['docetl_status']}")
    
    if not ai_status['docetl_available']:
        print("⚠️  Running in compatibility mode - some AI features will use fallback implementations")
        print("💡 Upgrade to Python 3.11+ for full AI capabilities")

@app.get("/api/v1/status")
async def api_status():
    """Get system status with database and Python version information"""
    try:
        # Get database info
        db_info = db_manager.get_database_info()
        db_status = db_manager.test_connection()
        
        # Get Python version info
        ai_status = get_ai_features_status()
        
        return {
            "api_version": "v1",
            "status": "operational",
            "python": {
                "version": ai_status["python_version"],
                "docetl_available": ai_status["docetl_available"],
                "full_ai_support": ai_status["full_ai_support"],
                "basic_ai_support": ai_status["basic_ai_support"]
            },
            "database": {
                "connected": db_status,
                "type": db_info.get("type", "unknown"),
                "version": db_info.get("version", "unknown"),
                "details": db_info
            },
            "features": {
                "document_processing": False,  # Will be enabled in Sprint 3
                "ai_extraction": ai_status["docetl_available"],
                "postgresql_migration": db_info.get("type") == "postgresql",
                "compatibility_mode": not ai_status["full_ai_support"]
            }
        }
    except Exception as e:
        return {
            "api_version": "v1",
            "status": "error",
            "error": str(e),
            "python": {
                "version": "unknown"
            },
            "database": {
                "connected": False,
                "type": "unknown"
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

@app.get("/api/v1/version")
async def version_info():
    """Get Python version and compatibility information"""
    from src.version_compat import get_ai_features_status, get_recommendations
    
    ai_status = get_ai_features_status()
    recommendations = get_recommendations()
    
    return {
        "python_version": ai_status["python_version"],
        "compatibility_status": recommendations["status"],
        "recommendation": recommendations["recommendation"],
        "ai_features": {
            "docetl_available": ai_status["docetl_available"],
            "docetl_status": ai_status["docetl_status"],
            "full_ai_support": ai_status["full_ai_support"],
            "basic_ai_support": ai_status["basic_ai_support"]
        },
        "upgrade_needed": not ai_status["full_ai_support"],
        "features_available": recommendations["features"]
    }

@app.get("/api/v1/documents")
async def list_documents(db: Session = Depends(get_db)):
    """List all documents"""
    documents = db.query(Document).all()
    return [{"id": doc.id, "filename": doc.filename, "status": doc.status} for doc in documents]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)