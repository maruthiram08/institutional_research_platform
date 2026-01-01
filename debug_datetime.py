#!/usr/bin/env python3
"""
Debug datetime serialization issues
"""

from src.document_processor import DocumentProcessor
from src.database_manager import get_db
import json
from datetime import datetime

def debug_datetime_issue():
    """Debug datetime serialization in document responses"""
    
    print("=== DATETIME SERIALIZATION DEBUG ===")
    print()
    
    processor = DocumentProcessor()
    db_gen = get_db()
    session = next(db_gen)
    
    try:
        # Get documents from processor
        documents = processor.list_documents(db=session)
        print(f"Found {len(documents)} documents")
        
        if documents:
            doc = documents[0]
            print(f"Document type: {type(doc)}")
            print(f"Document keys: {list(doc.keys())}")
            
            # Check datetime fields
            datetime_fields = ['uploaded_at', 'processing_started_at', 'processing_completed_at']
            for field in datetime_fields:
                if field in doc:
                    value = doc[field]
                    print(f"{field}: {value} (type: {type(value)})")
                    
                    # Test JSON serialization
                    try:
                        json.dumps({field: value})
                        print(f"  ✓ {field} JSON serializable")
                    except Exception as e:
                        print(f"  ✗ {field} JSON serialization failed: {e}")
                        
                        # Try to fix datetime
                        if isinstance(value, str):
                            try:
                                # Try to parse as datetime
                                dt_obj = datetime.fromisoformat(value.replace('Z', '+00:00'))
                                print(f"  → Parsed as datetime: {dt_obj}")
                            except Exception as parse_e:
                                print(f"  → String parsing failed: {parse_e}")
            
            # Test full JSON serialization
            print()
            print("Testing full document JSON serialization...")
            try:
                json_str = json.dumps(documents)
                print(f"✓ Full serialization successful, length: {len(json_str)}")
            except Exception as e:
                print(f"✗ Full serialization failed: {e}")
                
                # Try with datetime conversion
                try:
                    converted_docs = []
                    for doc in documents:
                        converted_doc = {}
                        for key, value in doc.items():
                            if isinstance(value, str) and ('date' in key or 'at' in key):
                                try:
                                    # Try to parse as datetime
                                    dt_obj = datetime.fromisoformat(value.replace(' ', 'T'))
                                    converted_doc[key] = dt_obj
                                except:
                                    converted_doc[key] = value
                            else:
                                converted_doc[key] = value
                        converted_docs.append(converted_doc)
                    
                    json_str = json.dumps(converted_docs, default=str)
                    print(f"✓ Converted serialization successful, length: {len(json_str)}")
                except Exception as convert_e:
                    print(f"✗ Converted serialization failed: {convert_e}")
                    
    except Exception as e:
        print(f"Debug failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass

if __name__ == "__main__":
    debug_datetime_issue()