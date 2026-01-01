#!/usr/bin/env python3
"""
Debug API Response Handling
"""

from fastapi.testclient import TestClient
from src.main import app

def debug_api_response():
    """Debug the exact API response issue"""
    
    print("=== API RESPONSE DEBUG ===")
    print()
    
    client = TestClient(app)
    
    # Test the documents endpoint
    print("Testing GET /api/v1/documents/")
    response = client.get("/api/v1/documents/")
    
    print(f"Status code: {response.status_code}")
    print(f"Response headers: {response.headers}")
    print(f"Response content type: {type(response.content)}")
    print(f"Response text: {response.text[:500]}...")
    
    if response.status_code == 200:
        try:
            json_data = response.json()
            print(f"JSON data type: {type(json_data)}")
            print(f"JSON data length: {len(json_data) if hasattr(json_data, '__len__') else 'N/A'}")
            
            if isinstance(json_data, list):
                print(f"First item type: {type(json_data[0])}")
                print(f"First item keys: {list(json_data[0].keys()) if isinstance(json_data[0], dict) else 'Not a dict'}")
            elif isinstance(json_data, dict):
                print(f"JSON keys: {list(json_data.keys())}")
            
        except Exception as e:
            print(f"JSON parsing failed: {e}")
    else:
        print(f"Error response: {response.json()}")

def test_direct_processor():
    """Test the document processor directly through the API"""
    print()
    print("=== DIRECT PROCESSOR TEST ===")
    
    from src.document_processor import DocumentProcessor
    from src.database_manager import get_db
    
    processor = DocumentProcessor()
    db_gen = get_db()
    session = next(db_gen)
    
    try:
        # Test the exact method the API calls
        documents = processor.list_documents(db=session)
        print(f"Processor returned: {type(documents)}")
        print(f"Number of documents: {len(documents)}")
        
        if documents:
            print(f"First document type: {type(documents[0])}")
            print(f"First document: {documents[0]}")
            
            # Try to serialize to JSON
            import json
            try:
                json_str = json.dumps(documents)
                print(f"JSON serialization: SUCCESS")
                print(f"JSON length: {len(json_str)}")
            except Exception as e:
                print(f"JSON serialization failed: {e}")
                
    except Exception as e:
        print(f"Processor test failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass

if __name__ == "__main__":
    debug_api_response()
    test_direct_processor()