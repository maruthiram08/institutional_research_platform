"""
Document Processing Module for Institutional Research Platform
Handles document upload, parsing, and AI processing using DocETL
"""

import os
import uuid
import shutil
from typing import List, Dict, Any, Optional
from pathlib import Path
import json
from datetime import datetime

from docetl.runner import DSLRunner
from docetl.dataset import Dataset
from docetl.utils import count_tokens, smart_sample
from sqlalchemy.orm import Session
from sqlalchemy import text
import pandas as pd

class DocumentProcessor:
    """Handles document upload, parsing, and AI processing"""
    
    def __init__(self, upload_dir: str = "uploads", max_file_size: int = 50 * 1024 * 1024):
        self.upload_dir = Path(upload_dir)
        self.max_file_size = max_file_size
        self.supported_formats = ['.pdf', '.docx', '.doc', '.txt', '.rtf']
        self.upload_dir.mkdir(exist_ok=True)
        
        # Create subdirectories
        (self.upload_dir / "processing").mkdir(exist_ok=True)
        (self.upload_dir / "completed").mkdir(exist_ok=True)
        (self.upload_dir / "failed").mkdir(exist_ok=True)
    
    def upload_document(self, file_path: str, original_filename: str, db) -> Dict[str, Any]:
        """Upload and process a document"""
        try:
            # Validate file
            if not self._validate_file(file_path, original_filename):
                return {"error": "Invalid file format or size", "status": "failed"}
            
            # Generate unique ID
            document_id = str(uuid.uuid4())
            
            # Create upload directory for this document
            doc_dir = self.upload_dir / "processing" / document_id
            doc_dir.mkdir(exist_ok=True)
            
            # Copy file to processing directory
            processed_path = doc_dir / original_filename
            shutil.copy2(file_path, processed_path)
            
            # Get file info
            file_size = processed_path.stat().st_size
            file_extension = processed_path.suffix.lower()
            
            # Create document record in database
            document_record = self._create_document_record(
                document_id=document_id,
                original_filename=original_filename,
                file_path=str(processed_path),
                file_size=file_size,
                file_extension=file_extension,
                db=db
            )
            
            # Process the document
            processing_result = self._process_document(
                document_id=document_id,
                file_path=str(processed_path),
                original_filename=original_filename,
                db=db
            )
            
            return {
                "document_id": document_id,
                "status": "completed",
                "file_path": str(processed_path),
                "file_size": file_size,
                "file_extension": file_extension,
                "processing_result": processing_result
            }
            
        except Exception as e:
            print(f"Error in upload_document: {e}")
            import traceback
            traceback.print_exc()
            if 'document_id' in locals():
                self._handle_processing_error(document_id, str(e), db)
            return {"error": str(e), "status": "failed"}
    
    def _validate_file(self, file_path: str, original_filename: str) -> bool:
        """Validate uploaded file"""
        try:
            file_path = Path(file_path)
            
            # Check file size
            if file_path.stat().st_size > self.max_file_size:
                return False
            
            # Check file extension
            file_extension = file_path.suffix.lower()
            if file_extension not in self.supported_formats:
                return False
            
            return True
        except Exception:
            return False
    
    def _create_document_record(self, document_id: str, original_filename: str, 
                              file_path: str, file_size: int, file_extension: str, db) -> Dict[str, Any]:
        """Create document record in database"""
        
        document_data = {
            "document_id": document_id,
            "filename": original_filename,
            "file_path": file_path,
            "file_size": file_size,
            "file_type": file_extension,
            "status": "uploaded",
            "uploaded_at": datetime.utcnow(),
            "processing_started_at": datetime.utcnow()
        }
        
        # Insert into database
        try:
            with db.begin():
                result = db.execute(
                    text("""
                    INSERT INTO documents (document_id, filename, file_path, file_size, file_type, status, uploaded_at, processing_started_at)
                    VALUES (:document_id, :filename, :file_path, :file_size, :file_type, :status, :uploaded_at, :processing_started_at)
                    RETURNING id, document_id, filename, status, uploaded_at
                    """),
                    document_data
                )
                return result.fetchone()
        except Exception as e:
            print(f"Database error in _create_document_record: {e}")
            raise
    
    def _process_document(self, document_id: str, file_path: str, original_filename: str, db) -> Dict[str, Any]:
        """Process the document using DocETL AI"""
        try:
            # Read document content
            content = self._extract_text(file_path, original_filename)
            
            # Count tokens for cost estimation
            tokens = count_tokens(content, 'gpt-4o')
            
            # Process with DocETL
            extraction_result = self._extract_institutional_data(content)
            
            # Update document status
            self._update_document_status(document_id, "completed", db)
            
            return {
                "content_extracted": True,
                "content_length": len(content),
                "tokens_processed": tokens,
                "extraction_result": extraction_result,
                "processing_time": 0  # Will be updated after processing
            }
            
        except Exception as e:
            self._update_document_status(document_id, "processing_failed", db)
            raise e
    
    def _extract_text(self, file_path: str, filename: str) -> str:
        """Extract text from document using appropriate method"""
        file_path = Path(file_path)
        file_extension = file_path.suffix.lower()
        
        if file_extension == '.pdf':
            return self._extract_pdf_text(file_path)
        elif file_extension in ['.docx', '.doc']:
            return self._extract_docx_text(file_path)
        elif file_extension == '.txt':
            return file_path.read_text(encoding='utf-8')
        elif file_extension == '.rtf':
            return self._extract_rtf_text(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_extension}")
    
    def _extract_pdf_text(self, file_path: Path) -> str:
        """Extract text from PDF using DocETL parsing tools"""
        try:
            from docetl.parsing_tools import pdf_to_text
            return pdf_to_text(str(file_path))
        except ImportError:
            # Fallback to basic extraction
            return self._basic_pdf_extraction(file_path)
    
    def _extract_docx_text(self, file_path: Path) -> str:
        """Extract text from DOCX using DocETL parsing tools"""
        try:
            from docetl.parsing_tools import docx_to_text
            return docx_to_text(str(file_path))
        except ImportError:
            # Fallback to basic extraction
            return self._basic_docx_extraction(file_path)
    
    def _extract_rtf_text(self, file_path: Path) -> str:
        """Extract text from RTF"""
        # For now, basic text extraction
        try:
            return file_path.read_text(encoding='utf-8')
        except:
            return ""
    
    def _basic_pdf_extraction(self, file_path: Path) -> str:
        """Basic PDF text extraction (fallback)"""
        # For now, return empty string - will implement proper PDF extraction
        return ""
    
    def _basic_docx_extraction(self, file_path: Path) -> str:
        """Basic DOCX text extraction (fallback)"""
        # For now, return empty string - will implement proper DOCX extraction
        return ""
    
    def _extract_institutional_data(self, content: str) -> Dict[str, Any]:
        """Extract institutional research data using DocETL AI"""
        try:
            # Create a DocETL configuration for extraction
            extraction_config = {
                "default_model": "gpt-4o-mini",
                "system_prompt": {
                    "dataset_description": "institutional research reports with investment recommendations and analysis",
                    "persona": "financial analyst extracting key investment data from research reports"
                },
                "datasets": {
                    "documents": {
                        "type": "file",
                        "path": "memory_data.json",
                        "source": "memory"
                    }
                },
                "operations": [
                    {
                        "name": "extract_institutional_data",
                        "type": "extract",
                        "document_keys": ["text"],
                        "prompt": '''Extract institutional research data from this document:
                        
                        Document: {{ input.text }}
                        
                        Please extract:
                        1. Company name and ticker
                        2. Investment recommendation (BUY/HOLD/SELL)
                        3. Price target and currency
                        4. Analyst name and institution
                        5. Key investment thesis (as bullet points)
                        6. Risk factors with probability/impact
                        7. Valuation metrics mentioned
                        8. Confidence level (0-1)
                        
                        Return structured JSON with all extracted information.
                        ''',
                        "output": {
                            "schema": {
                                "company": "string",
                                "ticker": "string",
                                "recommendation": "string",
                                "price_target": "number",
                                "price_target_currency": "string",
                                "analyst": "string",
                                "institution": "string",
                                "investment_thesis": "list[string]",
                                "risk_factors": "list[dict]",
                                "valuation_metrics": "dict",
                                "confidence": "number"
                            }
                        }
                    }
                ],
                "pipeline": {
                    "steps": [
                        {
                            "name": "extract_data",
                            "input": "documents",
                            "operations": ["extract_institutional_data"]
                        }
                    ],
                    "output": {
                        "type": "memory"
                    }
                }
            }
            
            # Create a temporary JSON file with the document data
            import tempfile
            import json
            import os
            
            with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as data_file:
                json.dump([{"text": content}], data_file)
                data_path = data_file.name
            
            with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as output_file:
                output_path = output_file.name
            
            try:
                # Update config with file paths
                extraction_config["datasets"]["documents"] = {
                    "type": "file",
                    "path": data_path
                }
                extraction_config["pipeline"]["output"] = {
                    "type": "file",
                    "path": output_path
                }
                
                # Create runner and execute
                runner = DSLRunner(extraction_config)
                runner.load_run_save()
                
                # Read the results
                with open(output_path, 'r') as f:
                    results = json.load(f)
                
                # Return the first result
                return results[0] if results else {}
                
            finally:
                # Clean up temporary files
                for path in [data_path, output_path]:
                    if os.path.exists(path):
                        os.unlink(path)
            
        except Exception as e:
            print(f"DocETL extraction error: {e}")
            import traceback
            print("Full DocETL error traceback:")
            traceback.print_exc()
            # Fallback to basic extraction
            return self._basic_extraction(content)
    
    def _basic_extraction(self, content: str) -> Dict[str, Any]:
        """Basic extraction when DocETL fails"""
        return {
            "content": content,
            "extraction_method": "basic",
            "confidence": 0.5
        }
    
    def _update_document_status(self, document_id: str, status: str, db):
        """Update document status in database"""
        with db.begin():
            db.execute(
                text("UPDATE documents SET status = :status, processing_completed_at = :completed_at WHERE document_id = :document_id"),
                {
                    "status": status,
                    "completed_at": datetime.utcnow() if status == "completed" else None,
                    "document_id": document_id
                }
            )
    
    def _handle_processing_error(self, document_id: str, error: str, db):
        """Handle processing errors"""
        self._update_document_status(document_id, "processing_failed", db)
        
        # Log error (implement proper logging)
        print(f"Processing error for document {document_id}: {error}")
    
    def get_document_status(self, document_id: str, db) -> Dict[str, Any]:
        """Get document status and processing results"""
        with db.begin():
            result = db.execute(
                text("SELECT * FROM documents WHERE document_id = :document_id"),
                {"document_id": document_id}
            )
            row = result.fetchone()
            return dict(row._mapping) if row else None
    
    def list_documents(self, status: Optional[str] = None, db = None) -> List[Dict[str, Any]]:
        """List documents with optional status filter"""
        query = "SELECT * FROM documents"
        params = {}
        
        if status:
            query += " WHERE status = :status"
            params["status"] = status
        
        query += " ORDER BY uploaded_at DESC"
        
        with db.begin():
            result = db.execute(text(query), params)
            documents = []
            for row in result.fetchall():
                documents.append(dict(row._mapping))
            return documents

def create_document_processor() -> DocumentProcessor:
    """Factory function to create document processor"""
    return DocumentProcessor()