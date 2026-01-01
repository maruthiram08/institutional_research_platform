#!/usr/bin/env python3
"""
Ultrathink Root Cause Analysis for SQLAlchemy Row Conversion Issue

PROBLEM: "cannot convert dictionary update sequence element #0 to a sequence"
LOCATION: list_documents() method in document_processor.py
IMPACT: Document listing API endpoint fails with 500 error
"""

from src.database_manager import get_db
from sqlalchemy import text
import traceback

def ultrathink_rca():
    """
    Ultrathink RCA approach:
    1. Reproduce the exact error
    2. Trace the full call stack
    3. Identify the root cause
    4. Implement the fix
    5. Verify the solution
    """
    
    print("=== ULTRATHINK RCA: SQLAlchemy Row Conversion ===")
    print()
    
    # Step 1: Reproduce the exact error
    print("1. REPRODUCING THE ERROR")
    print("-" * 40)
    
    try:
        from src.api.documents import router
        from fastapi.testclient import TestClient
        from src.main import app
        
        client = TestClient(app)
        response = client.get("/api/v1/documents/")
        print(f"Response status: {response.status_code}")
        print(f"Response detail: {response.json().get('detail', 'No detail')}")
        
    except Exception as e:
        print(f"Direct API test failed: {e}")
    
    # Step 2: Test the document processor directly
    print()
    print("2. TESTING DOCUMENT PROCESSOR DIRECTLY")
    print("-" * 40)
    
    try:
        from src.document_processor import DocumentProcessor
        
        processor = DocumentProcessor()
        db_gen = get_db()
        session = next(db_gen)
        
        print("Testing list_documents method...")
        result = processor.list_documents(db=session)
        print(f"Result type: {type(result)}")
        print(f"Result length: {len(result) if result else 0}")
        
        if result:
            print(f"First item type: {type(result[0])}")
            print(f"First item: {result[0]}")
            
    except Exception as e:
        print(f"Document processor test failed: {e}")
        traceback.print_exc()
        
        # Let's debug the row conversion step by step
        print()
        print("3. DEBUGGING ROW CONVERSION STEP-BY-STEP")
        print("-" * 40)
        
        try:
            with session.begin():
                result = session.execute(text("SELECT * FROM documents LIMIT 1"))
                rows = result.fetchall()
                
                print(f"Found {len(rows)} rows")
                if rows:
                    row = rows[0]
                    print(f"Row type: {type(row)}")
                    print(f"Row has _mapping: {hasattr(row, '_mapping')}")
                    
                    if hasattr(row, '_mapping'):
                        mapping = row._mapping
                        print(f"Mapping type: {type(mapping)}")
                        print(f"Mapping keys: {list(mapping.keys())}")
                        
                        # Try to convert to dict
                        try:
                            row_dict = dict(mapping)
                            print(f"Dict conversion successful: {row_dict}")
                        except Exception as dict_e:
                            print(f"Dict conversion failed: {dict_e}")
                            
                            # Try manual conversion
                            try:
                                manual_dict = {}
                                for key in mapping.keys():
                                    manual_dict[key] = mapping[key]
                                print(f"Manual conversion: {manual_dict}")
                            except Exception as manual_e:
                                print(f"Manual conversion failed: {manual_e}")
                                
        except Exception as inner_e:
            print(f"Inner debug failed: {inner_e}")
    
    finally:
        # Close generator
        try:
            next(db_gen)
        except StopIteration:
            pass

def analyze_docetl_error():
    """Analyze the DocETL pipeline error"""
    print()
    print("=== DOCETL PIPELINE ERROR ANALYSIS ===")
    print()
    
    # Check DocETL documentation and proper usage
    try:
        from docetl.runner import DSLRunner
        import inspect
        
        print("1. DOCETL RUNNER ANALYSIS")
        print("-" * 40)
        print(f"DSLRunner available: {DSLRunner is not None}")
        
        # Check the constructor signature
        sig = inspect.signature(DSLRunner.__init__)
        print(f"DSLRunner.__init__ signature: {sig}")
        
        # Check if there are any required parameters we're missing
        params = list(sig.parameters.keys())
        print(f"Parameters: {params}")
        
        # Check for pipeline parameter specifically
        if 'pipeline' in params:
            print("❌ ISSUE FOUND: DSLRunner expects 'pipeline' parameter")
            print("   Current code is passing entire config, not just pipeline")
            
    except Exception as e:
        print(f"DocETL analysis failed: {e}")

if __name__ == "__main__":
    ultrathink_rca()
    analyze_docetl_error()