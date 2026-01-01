#!/usr/bin/env python3
"""
Test document processor directly
"""

import tempfile
import os
from src.document_processor import DocumentProcessor

def test_processor():
    """Test document processor"""
    try:
        processor = DocumentProcessor()
        
        # Create a test file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write('''
INSTITUTIONAL RESEARCH REPORT

Company: TechCorp Inc.
Analyst: John Smith
Date: December 2024

EXECUTIVE SUMMARY
TechCorp Inc. shows strong growth potential with innovative AI solutions.

RECOMMENDATION: BUY
PRICE TARGET: $150
RATING: Outperform

KEY HIGHLIGHTS:
- Revenue growth of 25% YoY
- Strong market position in AI sector
- Experienced management team
''')
            test_file_path = f.name
        
        try:
            # Test file validation
            is_valid = processor._validate_file(test_file_path, 'test_report.txt')
            print(f"File validation: {is_valid}")
            
            if is_valid:
                # Test text extraction
                content = processor._extract_text(test_file_path, 'test_report.txt')
                print(f"Extracted content length: {len(content)}")
                print(f"Content preview: {content[:200]}...")
                
        finally:
            os.unlink(test_file_path)
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_processor()