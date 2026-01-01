#!/usr/bin/env python3
"""
Test DocETL direct usage to understand the correct API
"""

from docetl.runner import DSLRunner
import tempfile
import json

def test_docetl_direct():
    """Test DocETL with the correct configuration and methods"""
    
    print("=== TESTING DOCETL DIRECT USAGE ===")
    print()
    
    # Test content
    content = """
    INSTITUTIONAL RESEARCH REPORT
    
    Company: TechCorp Inc. (NASDAQ: TECH)
    Analyst: John Smith, Goldman Sachs
    
    INVESTMENT RECOMMENDATION: BUY
    PRICE TARGET: $150
    
    This is a test document for DocETL processing.
    """
    
    # Create proper DocETL configuration
    config = {
        "default_model": "gpt-4o-mini",
        "datasets": {
            "documents": {
                "type": "memory",
                "data": [{"text": content}]
            }
        },
        "operations": [
            {
                "name": "extract_data",
                "type": "extract",
                "document_keys": ["text"],
                "prompt": "Extract company name, ticker, recommendation, and price target from: {{ input.text }}",
                "output": {
                    "schema": {
                        "company": "string",
                        "ticker": "string", 
                        "recommendation": "string",
                        "price_target": "string"
                    }
                }
            }
        ],
        "pipeline": {
            "steps": [
                {
                    "name": "process_documents",
                    "input": "documents",
                    "operations": ["extract_data"]
                }
            ]
        }
    }
    
    try:
        print("1. Creating DSLRunner...")
        runner = DSLRunner(config)
        print("✓ DSLRunner created successfully")
        
        print("\n2. Running pipeline...")
        # Try different methods to run the pipeline
        
        # Method 1: Try run() instead of load_run_save()
        try:
            print("Trying runner.run()...")
            result = runner.run()
            print(f"✓ runner.run() successful: {result}")
        except Exception as e:
            print(f"✗ runner.run() failed: {e}")
        
        # Method 2: Try to access the results directly
        try:
            print("\nTrying to access results directly...")
            # Check if there are methods to get results without saving
            if hasattr(runner, 'results'):
                print(f"✓ runner.results: {runner.results}")
            elif hasattr(runner, 'get_results'):
                print(f"✓ runner.get_results(): {runner.get_results()}")
            else:
                print("No direct result access methods found")
                
                # Check all available methods
                methods = [method for method in dir(runner) if not method.startswith('_')]
                print(f"Available methods: {methods}")
                
        except Exception as e:
            print(f"✗ Direct access failed: {e}")
            
        # Method 3: Try with temporary output file
        try:
            print("\nTrying with temporary output file...")
            temp_config = config.copy()
            temp_config["pipeline"]["output"] = {
                "type": "file",
                "path": "/tmp/docetl_output.json"
            }
            
            temp_runner = DSLRunner(temp_config)
            temp_runner.load_run_save()
            
            # Read the results
            with open("/tmp/docetl_output.json", "r") as f:
                results = json.load(f)
            print(f"✓ Temporary file method successful: {results}")
            
        except Exception as e:
            print(f"✗ Temporary file method failed: {e}")
            
    except Exception as e:
        print(f"✗ DSLRunner creation failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_docetl_direct()