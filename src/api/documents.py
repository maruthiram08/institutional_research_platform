"""
Document API Endpoints for Institutional Research Platform
Handles document upload, processing, and management
"""

from fastapi import APIRouter, HTTPException, Depends, UploadFile, File, Form
from fastapi.responses import JSONResponse
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import text
from pathlib import Path
import uuid
import tempfile
import shutil

from src.document_processor import DocumentProcessor, create_document_processor
from src.database_manager import get_db
from src.database import Document as DocumentModel
from src.models import DocumentResponse

router = APIRouter(prefix="/api/v1/documents", tags=["documents"])

# Initialize document processor
doc_processor = create_document_processor()

@router.post("/upload", response_model=dict)
async def upload_document(
    file: UploadFile = File(...),
    description: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    """Upload and process a document"""
    try:
        # Validate file
        if not file.filename:
            raise HTTPException(status_code=400, detail="No file provided")
        
        # Check file size
        if file.size > 50 * 1024 * 1024:  # 50MB limit
            raise HTTPException(status_code=400, detail="File too large (max 50MB)")
        
        # Check file format
        file_extension = Path(file.filename).suffix.lower()
        supported_formats = ['.pdf', '.docx', '.doc', '.txt', '.rtf']
        if file_extension not in supported_formats:
            raise HTTPException(
                status_code=400, 
                detail=f"Unsupported file format. Supported: {', '.join(supported_formats)}"
            )
        
        # Create temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix=file_extension) as tmp_file:
            shutil.copyfileobj(file.file, tmp_file)
            tmp_path = tmp_file.name
        
        try:
            # Process document
            result = doc_processor.upload_document(
                file_path=tmp_path,
                original_filename=file.filename,
                db=db
            )
            
            if result["status"] == "failed":
                raise HTTPException(status_code=400, detail=result.get("error", "Processing failed"))
            
            return {
                "success": True,
                "document_id": result["document_id"],
                "filename": file.filename,
                "file_size": result["file_size"],
                "file_extension": result["file_extension"],
                "processing_result": result["processing_result"],
                "status": result["status"]
            }
            
        finally:
            # Clean up temporary file
            Path(tmp_path).unlink(missing_ok=True)
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@router.get("/", response_model=List[DocumentResponse])
async def list_documents(
    status: Optional[str] = None,
    limit: int = 50,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    """List documents with optional filtering"""
    try:
        documents = doc_processor.list_documents(status=status, db=db)
        
        # Apply pagination
        start = offset
        end = offset + limit
        paginated_docs = documents[start:end]
        
        return paginated_docs
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list documents: {str(e)}")

@router.get("/{document_id}", response_model=dict)
async def get_document(
    document_id: str,
    db: Session = Depends(get_db)
):
    """Get specific document details"""
    try:
        document = doc_processor.get_document_status(document_id, db)
        
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        return dict(document)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get document: {str(e)}")

@router.delete("/{document_id}", response_model=dict)
async def delete_document(
    document_id: str,
    db: Session = Depends(get_db)
):
    """Delete a document"""
    try:
        document = doc_processor.get_document_status(document_id, db)
        
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        # Delete from database
        db.execute(
            text("DELETE FROM documents WHERE document_id = :document_id"),
            {"document_id": document_id}
        )
        db.commit()
        
        # Delete file
        if document.get('file_path'):
            file_path = Path(document['file_path'])
            if file_path.exists():
                file_path.unlink()
        
        return {"success": True, "message": "Document deleted successfully"}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete document: {str(e)}")

@router.get("/{document_id}/status", response_model=dict)
async def get_document_status(
    document_id: str,
    db: Session = Depends(get_db)
):
    """Get document processing status"""
    try:
        document = doc_processor.get_document_status(document_id, db)
        
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        return {
            "document_id": document["document_id"],
            "status": document["status"],
            "filename": document["filename"],
            "file_size": document["file_size"],
            "uploaded_at": document["uploaded_at"].isoformat() if document["uploaded_at"] else None,
            "processing_started_at": document["processing_started_at"].isoformat() if document["processing_started_at"] else None,
            "processing_completed_at": document["processing_completed_at"].isoformat() if document["processing_completed_at"] else None
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get document status: {str(e)}")

@router.post("/{document_id}/reprocess", response_model=dict)
async def reprocess_document(
    document_id: str,
    db: Session = Depends(get_db)
):
    """Reprocess a document"""
    try:
        document = doc_processor.get_document_status(document_id, db)
        
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        if document["status"] not in ["completed", "processing_failed"]:
            raise HTTPException(status_code=400, detail="Document cannot be reprocessed in current status")
        
        # Reprocess document
        result = doc_processor.reprocess_document(document_id, db)
        
        return {
            "success": True,
            "document_id": document_id,
            "status": result["status"],
            "processing_result": result.get("processing_result", {})
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to reprocess document: {str(e)}")

@router.get("/upload/formats", response_model=dict)
async def get_supported_formats():
    """Get supported file formats"""
    return {
        "supported_formats": doc_processor.supported_formats,
        "max_file_size": doc_processor.max_file_size,
        "description": "Supported document formats for institutional research processing"
   }

@router.post("/upload/test", response_model=dict)
async def test_upload_endpoint(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Test upload endpoint (for development)"""
    try:
        # Just validate and return basic info
        if not file.filename:
            raise HTTPException(status_code=400, detail="No file provided")
        
        return {
            "filename": file.filename,
            "content_type": file.content_type,
            "file_size": file.size,
            "status": "validated"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Test failed: {str(e)}")