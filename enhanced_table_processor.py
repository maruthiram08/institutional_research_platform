"""
Enhanced Table and Chart Data Processor for Institutional Research
Advanced extraction of structured data from financial tables and charts
"""

import pdfplumber
import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import json

@dataclass
class FinancialTable:
    """Structured representation of financial table data"""
    table_id: str
    title: str
    headers: List[str]
    data: List[List[Any]]
    metadata: Dict[str, Any]
    financial_metrics: Dict[str, float]

@dataclass
class ChartData:
    """Structured representation of chart data"""
    chart_id: str
    chart_type: str
    title: str
    x_axis: List[str]
    y_axis: List[float]
    series: List[Dict[str, Any]]
    metadata: Dict[str, Any]

class EnhancedTableProcessor:
    """Advanced processor for institutional research tables and charts"""
    
    def __init__(self):
        self.processed_tables = []
        self.processed_charts = []
        self.financial_metrics = {}
    
    def extract_structured_tables(self, pdf_path: str) -> List[FinancialTable]:
        """Extract financial tables with complete structure and metadata"""
        
        tables = []
        
        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages, 1):
                page_tables = page.extract_tables()
                
                for table_idx, table in enumerate(page_tables):
                    if table and len(table) > 0:
                        financial_table = self._process_financial_table(
                            table, page_num, table_idx
                        )
                        if financial_table:
                            tables.append(financial_table)
        
        return tables
    
    def _process_financial_table(self, raw_table: List[List[Any]], page_num: int, table_idx: int) -> Optional[FinancialTable]:
        """Process raw table data into structured FinancialTable"""
        
        try:
            # Clean and structure the table data
            cleaned_data = self._clean_table_data(raw_table)
            
            if not cleaned_data or len(cleaned_data) < 2:
                return None
            
            # Extract headers (first row or detect from context)
            headers = self._extract_headers(cleaned_data)
            
            # Extract data rows
            data_rows = cleaned_data[1:] if len(cleaned_data) > 1 else cleaned_data
            
            # Extract financial metrics from the table
            metrics = self._extract_financial_metrics(cleaned_data, headers)
            
            # Create structured table
            table = FinancialTable(
                table_id=f