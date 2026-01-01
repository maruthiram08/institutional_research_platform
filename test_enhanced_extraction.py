#!/usr/bin/env python3
"""
Test Enhanced Chart/Table Data Extraction
Demonstrate advanced extraction of structured financial data
"""

import pdfplumber
import json
from datetime import datetime

def test_enhanced_extraction():
    """Test the enhanced table and chart extraction capabilities"""
    
    print('🧪 TESTING ENHANCED CHART/TABLE EXTRACTION')
    print('=' * 60)
    
    pdf_path = 'samplereports/HDFC_Securities_sees_11%_UPSIDE_in_Max_Healthcare_Institute_1.pdf'
    
    print('🔍 TESTING ENHANCED EXTRACTION ON REAL HDFC REPORT:')
    print()
    
    try:
        with pdfplumber.open(pdf_path) as pdf:
            # Extract comprehensive table data
            all_tables = []
            
            for page_num, page in enumerate(pdf.pages, 1):
                print(f'📄 Processing Page {page_num}:')
                
                tables = page.extract_tables()
                
                for table_idx, table in enumerate(tables):
                    if table and len(table) > 0:
                        print(f'   📊 Table {table_idx+1}:')
                        
                        # Show table structure
                        print(f'      Rows: {len(table)}, Columns: {len(table[0]) if table[0] else 0}')
                        
                        # Show first few rows with structure
                        for i, row in enumerate(table[:5]):
                            if row:
                                # Clean None values for display
                                clean_row = [str(cell) if cell is not None else '' for cell in row]
                                print(f'      Row {i+1}: {clean_row}')
                        
                        # Extract key financial metrics if present
                        financial_data = extract_financial_metrics(table)
                        if financial_data:
                            print(f'      💰 Financial Metrics: {financial_data}')
                        
                        print()
                
                # Extract comprehensive text for analysis
                text = page.extract_text()
                if text:
                    # Look for specific financial patterns
                    import re
                    
                    # Find financial metrics patterns
                    revenue_pattern = re.findall(r'Revenue.*?(\d+(?:,\d{3})*(?:\.\d+)?)', text)
                    ebitda_pattern = re.findall(r'EBITDA.*?(\d+(?:,\d{3})*(?:\.\d+)?)', text)
                    margin_pattern = re.findall(r'margin.*?(\\d+(?:\.\d+)?%)', text)
                    
                    print(f'   💰 Revenue figures: {len(revenue_pattern)} found')
                    print(f'   📊 EBITDA figures: {len(ebitda_pattern)} found')
                    print(f'   📈 Margin percentages: {len(margin_pattern)} found')
                
                print()
    
    except Exception as e:
        print(f'❌ Error in enhanced extraction test: {e}')
        import traceback
        traceback.print_exc()

def extract_financial_metrics(table_data):
    """Extract key financial metrics from table data"""
    metrics = {}
    
    if not table_data or len(table_data) < 2:
        return metrics
    
    # Look for common financial metric patterns
    headers = [str(cell) if cell is not None else '' for cell in table_data[0]]
    
    # Check for revenue, EBITDA, margins
    for i, header in enumerate(headers):
        header_lower = header.lower()
        if 'revenue' in header_lower or 'sales' in header_lower:
            metrics['revenue_column'] = i
        elif 'ebitda' in header_lower:
            metrics['ebitda_column'] = i
        elif 'margin' in header_lower:
            metrics['margin_column'] = i
        elif 'target' in header_lower and 'price' in header_lower:
            metrics['target_price_column'] = i
    
    return metrics

if __name__ == "__main__":
    test_enhanced_extraction()
"