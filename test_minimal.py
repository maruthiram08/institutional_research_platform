#!/usr/bin/env python3
"""
Minimal test to reproduce the database error
"""

from src.database_manager import get_db
from src.document_processor import DocumentProcessor
from sqlalchemy import text

def test_document_processor():
    """Test document processor with database"""
    try:
        # Get database session
        db_gen = get_db()
        session = next(db_gen)
        
        print(f"Session type: {type(session)}")
        print(f"Session has execute: {hasattr(session, 'execute')}")
        
        # Test database operation
        result = session.execute(text("SELECT 1"))
        print(f"Test query result: {result.fetchone()}")
        
        # Test document processor
        processor = DocumentProcessor()
        
        # Test creating a document record
        doc_data = {
            "document_id": "test-123",
            "filename": "test.txt",
            "file_path": "/tmp/test.txt",
            "file_size": 100,
            "file_type": ".txt",
            "status": "uploaded",
            "uploaded_at": "2024-01-01",
            "processing_started_at": "2024-01-01"
        }
        
        result = session.execute(
            text("""
            INSERT INTO documents (document_id, filename, file_path, file_size, file_type, status, uploaded_at, processing_started_at)
            VALUES (:document_id, :filename, :file_path, :file_size, :file_type, :status, :uploaded_at, :processing_started_at)
            RETURNING id, document_id, filename, status, uploaded_at
            """),
            doc_data
        )
        
        session.commit()
        print(f"Document record created: {result.fetchone()}")
        
        # Close generator
        try:
            next(db_gen)
        except StopIteration:
            pass
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_document_processor()