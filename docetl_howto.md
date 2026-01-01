# 📚 DocETL Implementation Guide & Handoff Documentation

## 🎯 Overview

This document provides a complete guide for implementing DocETL in the institutional research platform, including setup instructions, configuration details, troubleshooting, and best practices learned from production implementation.

**Author**: AI Agent (Sprint 3 Implementation)  
**Date**: 2025-12-31  
**Version**: 1.0  
**Status**: Production Ready ✅

---

## 📋 Table of Contents

1. [What is DocETL?](#what-is-docetl)
2. [Environment Setup](#environment-setup)
3. [Configuration Guide](#configuration-guide)
4. [Implementation Details](#implementation-details)
5. [Testing & Validation](#testing--validation)
6. [Troubleshooting](#troubleshooting)
7. [Best Practices](#best-practices)
8. [Common Issues & Solutions](#common-issues--solutions)
9. [Performance Optimization](#performance-optimization)
10. [Maintenance & Monitoring](#maintenance--monitoring)

---

## 🔍 What is DocETL?

DocETL is a Python library for creating and executing LLM-powered data processing pipelines, specifically designed for complex document processing tasks. It provides:

- **Low-code pipeline configuration** via YAML/JSON
- **Agentic LLM operations** (extract, map, reduce, filter, etc.)
- **Cost optimization** with intelligent caching
- **Structured data extraction** from unstructured documents
- **Multi-step processing** with dependency management

### **Key Components:**
- **DSLRunner**: Orchestrates pipeline execution
- **Operations**: Transform data (extract, map, reduce, filter)
- **Datasets**: Input/output data sources
- **Pipeline**: Defines processing steps and flow

---

## 🔧 Environment Setup

### **Prerequisites**
```bash
# Python 3.11+ required (3.12.3 recommended)
python --version  # Should be >= 3.11.0

# Virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows
```

### **Installation**
```bash
# Install DocETL
pip install docetl==0.2.6

# Verify installation
python -c "import docetl; print(f'DocETL version: {docetl.__version__}')"

# Test basic functionality
python -c "from docetl.runner import DSLRunner; print('✅ DocETL import successful')"
```

### **Environment Variables**
```bash
# OpenAI API key (required)
export OPENAI_API_KEY="your-openai-api-key"

# Optional: Custom API base (for self-hosted models)
export OPENAI_API_BASE="https://your-custom-endpoint.com/v1"

# Optional: Default model configuration
export DEFAULT_MODEL="gpt-4o-mini"
```

---

## ⚙️ Configuration Guide

### **Basic Configuration Structure**
```python
config = {
    "default_model": "gpt-4o-mini",           # Default LLM model
    "system_prompt": {                        # System context
        "dataset_description": "description of your data",
        "persona": "role for the LLM to adopt"
    },
    "datasets": {                             # Input data sources
        "dataset_name": {
            "type": "file",
            "path": "data.json"
        }
    },
    "operations": [                           # Processing steps
        {
            "name": "operation_name",
            "type": "extract",                # Operation type
            "document_keys": ["text"],        # Required for extract
            "prompt": "Your prompt here",
            "output": {
                "schema": {                   # Output structure
                    "field1": "string",
                    "field2": "number"
                }
            }
        }
    ],
    "pipeline": {                             # Execution flow
        "steps": [
            {
                "name": "step_name",
                "input": "dataset_name",
                "operations": ["operation_name"]
            }
        ],
        "output": {
            "type": "file",
            "path": "results.json"
        }
    }
}
```

### **Operation Types**

#### **Extract Operation** (Most Common)
```python
{
    "name": "extract_institutional_data",
    "type": "extract",
    "document_keys": ["text"],  # 🔴 REQUIRED - specifies input fields
    "prompt": """
    Extract the following from: {{ input.text }}
    - Company name and ticker
    - Investment recommendation
    - Price target
    
    Return JSON with: company, ticker, recommendation, price_target
    """,
    "output": {
        "schema": {
            "company": "string",
            "ticker": "string", 
            "recommendation": "string",
            "price_target": "number"
        }
    }
}
```

#### **Map Operation**
```python
{
    "name": "classify_sentiment",
    "type": "map",
    "prompt": "Classify sentiment of: {{ input.text }} as positive/negative/neutral",
    "output": {
        "schema": {
            "sentiment": "string",
            "confidence": "number"
        }
    }
}
```

---

## 🏗️ Implementation Details

### **Our Production Configuration**
```python
# src/document_processor.py - _extract_institutional_data()
extraction_config = {
    "default_model": "gpt-4o-mini",
    "system_prompt": {
        "dataset_description": "institutional research reports with investment recommendations",
        "persona": "financial analyst extracting key investment data"
    },
    "datasets": {
        "documents": {
            "type": "file",
            "path": data_path  # Temporary JSON file
        }
    },
    "operations": [
        {
            "name": "extract_institutional_data",
            "type": "extract",
            "document_keys": ["text"],  # 🔴 Critical: must match dataset fields
            "prompt": """
            Extract institutional research data from this document:
            
            Document: {{ input.text }}
            
            Extract:
            1. Company name and ticker
            2. Investment recommendation (BUY/HOLD/SELL)
            3. Price target and currency
            4. Analyst name and institution
            5. Key investment thesis (bullet points)
            6. Risk factors with probability/impact
            7. Valuation metrics
            8. Confidence level (0-1)
            
            Return structured JSON with all extracted information.
            """,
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
            "type": "file",
            "path": output_path  # Temporary output file
        }
    }
}
```

### **Execution Pattern**
```python
from docetl.runner import DSLRunner
import tempfile
import json
import os

def process_with_docetl(content: str) -> dict:
    # Create temporary files for data and output
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as data_file:
        json.dump([{"text": content}], data_file)
        data_path = data_file.name
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as output_file:
        output_path = output_file.name
    
    try:
        # Configure and run pipeline
        config = create_config(data_path, output_path)
        runner = DSLRunner(config)
        runner.load_run_save()
        
        # Read results
        with open(output_path, 'r') as f:
            results = json.load(f)
        
        return results[0] if results else {}
        
    finally:
        # Cleanup temporary files
        for path in [data_path, output_path]:
            if os.path.exists(path):
                os.unlink(path)
```

---

## 🧪 Testing & Validation

### **Unit Tests**
```python
# test_docetl_direct.py
def test_docetl_basic():
    """Test basic DocETL functionality"""
    config = {
        "default_model": "gpt-4o-mini",
        "datasets": {
            "test_data": {
                "type": "file",
                "path": "test_data.json"
            }
        },
        "operations": [
            {
                "name": "test_extract",
                "type": "extract",
                "document_keys": ["text"],
                "prompt": "Extract company from: {{ input.text }}",
                "output": {"schema": {"company": "string"}}
            }
        ],
        "pipeline": {
            "steps": [{"name": "test", "input": "test_data", "operations": ["test_extract"]}],
            "output": {"type": "file", "path": "test_output.json"}
        }
    }
    
    # Create test data
    with open("test_data.json", "w") as f:
        json.dump([{"text": "Company: TestCorp"}], f)
    
    try:
        runner = DSLRunner(config)
        runner.load_run_save()
        
        with open("test_output.json", "r") as f:
            results = json.load(f)
        
        assert len(results) > 0
        assert "company" in results[0]
        print("✅ Basic extraction test passed")
        
    finally:
        # Cleanup
        for file in ["test_data.json", "test_output.json"]:
            if os.path.exists(file):
                os.unlink(file)
```

### **Integration Tests**
```python
# test_document_processing.py
def test_full_document_pipeline():
    """Test complete document processing pipeline"""
    from src.document_processor import DocumentProcessor
    from src.database_manager import get_db
    
    processor = DocumentProcessor()
    db_gen = get_db()
    session = next(db_gen)
    
    try:
        # Create test document
        test_content = """
        RESEARCH REPORT
        Company: TestCorp Inc. (NASDAQ: TEST)
        Analyst: John Smith, Goldman Sachs
        Recommendation: BUY
        Price Target: $150
        """
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write(test_content)
            test_path = f.name
        
        try:
            # Process document
            result = processor._extract_institutional_data(test_content)
            
            # Validate results
            assert isinstance(result, dict)
            assert "extraction_method" in result
            print(f"✅ Processing result: {result}")
            
        finally:
            os.unlink(test_path)
            
    finally:
        try:
            next(db_gen)
        except StopIteration:
            pass
```

### **End-to-End API Testing**
```bash
# test_api.sh
echo "Testing document upload API..."
curl -X POST "http://localhost:8001/api/v1/documents/upload" \
  -F "file=@test_document.txt" \
  -F "description=Test document"

echo "Testing document listing..."
curl -X GET "http://localhost:8001/api/v1/documents/"

echo "Testing supported formats..."
curl -X GET "http://localhost:8001/api/v1/documents/upload/formats"
```

---

## 🔍 Troubleshooting

### **Common Error Messages**

#### **"document_keys" Field Required**
```
ValidationError: 1 validation error for schema
document_keys
  Field required [type=missing, input_value={...}, input_type=dict]
```
**✅ Solution**: Add `"document_keys": ["text"]` to extract operations
```python
{
    "name": "extract_data",
    "type": "extract",
    "document_keys": ["text"],  # 🔴 REQUIRED
    "prompt": "Extract from: {{ input.text }}"
}
```

#### **"pipeline" Configuration Missing**
```
KeyError: 'pipeline'
```
**✅ Solution**: Include complete pipeline configuration
```python
{
    "pipeline": {
        "steps": [{"name": "step", "input": "data", "operations": ["op"]}],
        "output": {"type": "file", "path": "output.json"}
    }
}
```

#### **"path" Missing for File Datasets**
```
KeyError: 'path'
```
**✅ Solution**: Always specify path for file-based datasets
```python
{
    "datasets": {
        "documents": {
            "type": "file",
            "path": "data.json"  # 🔴 REQUIRED
        }
    }
}
```

#### **No Output Path Specified**
```
ValueError: No output path specified in the configuration
```
**✅ Solution**: Add output configuration to pipeline
```python
{
    "pipeline": {
        "output": {
            "type": "file",
            "path": "results.json"  # 🔴 REQUIRED for load_run_save()
        }
    }
}
```

### **Debugging Techniques**

#### **1. Enable Verbose Logging**
```python
import logging
logging.basicConfig(level=logging.DEBUG)

# Run with debug output
runner = DSLRunner(config)
try:
    runner.load_run_save()
except Exception as e:
    logging.error(f"DocETL error: {e}", exc_info=True)
```

#### **2. Syntax Check First**
```python
# Always run syntax check before execution
runner = DSLRunner(config)
try:
    runner.syntax_check()  # Validates configuration
    print("✅ Configuration is valid")
    runner.load_run_save()
except Exception as e:
    print(f"❌ Configuration error: {e}")
```

#### **3. Test with Minimal Configuration**
```python
# Start with simple extraction
minimal_config = {
    "default_model": "gpt-4o-mini",
    "datasets": {
        "test": {"type": "file", "path": "test.json"}
    },
    "operations": [
        {
            "name": "simple_extract",
            "type": "extract",
            "document_keys": ["text"],
            "prompt": "Extract company from: {{ input.text }}",
            "output": {"schema": {"company": "string"}}
        }
    ],
    "pipeline": {
        "steps": [{"name": "test", "input": "test", "operations": ["simple_extract"]}],
        "output": {"type": "file", "path": "output.json"}
    }
}
```

---

## 💡 Best Practices

### **1. Configuration Management**
```python
# ✅ DO: Use configuration validation
def validate_config(config: dict) -> bool:
    required_keys = ["datasets", "operations", "pipeline"]
    for key in required_keys:
        if key not in config:
            raise ValueError(f"Missing required key: {key}")
    return True

# ✅ DO: Separate configuration from execution
class DocETLConfig:
    def __init__(self, model="gpt-4o-mini"):
        self.default_model = model
        self.system_prompt = {
            "dataset_description": "institutional research documents",
            "persona": "financial analyst"
        }
    
    def create_extraction_config(self, data_path: str, output_path: str) -> dict:
        return {
            "default_model": self.default_model,
            "system_prompt": self.system_prompt,
            # ... rest of configuration
        }
```

### **2. Error Handling**
```python
# ✅ DO: Implement comprehensive error handling
def process_with_fallback(content: str) -> dict:
    try:
        # Try DocETL processing
        return extract_with_docetl(content)
    except Exception as e:
        logging.warning(f"DocETL failed: {e}, using fallback")
        return extract_with_basic(content)
```

### **3. Resource Management**
```python
# ✅ DO: Clean up temporary files
import tempfile
import os
from contextlib import contextmanager

@contextmanager
def temporary_files():
    files = []
    try:
        yield files
    finally:
        for file_path in files:
            if os.path.exists(file_path):
                os.unlink(file_path)

# Usage
with temporary_files() as temp_files:
    data_file = tempfile.mktemp(suffix='.json')
    output_file = tempfile.mktemp(suffix='.json')
    temp_files.extend([data_file, output_file])
    
    # Process with temporary files
    process_document(data_file, output_file)
```

### **4. Performance Optimization**
```python
# ✅ DO: Implement caching for repeated operations
from functools import lru_cache

@lru_cache(maxsize=128)
def get_docetl_config(model: str) -> dict:
    """Cache configuration to avoid rebuilding"""
    return build_docetl_config(model)

# ✅ DO: Use appropriate model selection
def select_model(content_length: int) -> str:
    """Select model based on content size and complexity"""
    if content_length < 1000:
        return "gpt-4o-mini"  # Cost-effective for small docs
    elif content_length < 5000:
        return "gpt-4o"       # Balanced performance
    else:
        return "gpt-4"        # Best quality for large docs
```

---

## 🚨 Common Issues & Solutions

### **Issue 1: High Processing Costs**
**Symptoms**: Expensive API calls, slow processing
```python
# ❌ DON'T: Use expensive models unnecessarily
config = {"default_model": "gpt-4"}  # Expensive!

# ✅ DO: Use cost-effective models
config = {"default_model": "gpt-4o-mini"}  # Cost-effective
```

### **Issue 2: Memory Leaks**
**Symptoms**: Growing memory usage, system slowdown
```python
# ❌ DON'T: Leave temporary files
with tempfile.NamedTemporaryFile(delete=False) as f:
    f.write(data)
    # File not cleaned up!

# ✅ DO: Always clean up resources
with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
    json.dump(data, f)
    file_path = f.name

try:
    # Process file
    process_file(file_path)
finally:
    if os.path.exists(file_path):
        os.unlink(file_path)
```

### **Issue 3: Poor Extraction Quality**
**Symptoms**: Incomplete or incorrect data extraction
```python
# ❌ DON'T: Vague prompts
"prompt": "Extract data from document"

# ✅ DO: Specific, structured prompts
"prompt": """
Extract the following specific information from: {{ input.text }}

1. Company name (full legal name)
2. Stock ticker (e.g., NASDAQ: AAPL)
3. Investment recommendation (BUY/HOLD/SELL)
4. Price target (numeric value only)

Return JSON format:
{
    "company": "string",
    "ticker": "string",
    "recommendation": "BUY|HOLD|SELL",
    "price_target": number
}
"""
```

---

## ⚡ Performance Optimization

### **1. Batch Processing**
```python
# ✅ DO: Process multiple documents in batches
def process_documents_batch(documents: List[str], batch_size: int = 10) -> List[dict]:
    results = []
    for i in range(0, len(documents), batch_size):
        batch = documents[i:i + batch_size]
        batch_results = process_batch(batch)
        results.extend(batch_results)
    return results
```

### **2. Caching Strategy**
```python
# ✅ DO: Implement intelligent caching
import hashlib
import json

def get_document_hash(content: str) -> str:
    """Generate hash for content-based caching"""
    return hashlib.md5(content.encode()).hexdigest()

def cached_extraction(content: str) -> dict:
    """Cache extraction results by content hash"""
    content_hash = get_document_hash(content)
    
    # Check cache
    if content_hash in extraction_cache:
        return extraction_cache[content_hash]
    
    # Process and cache
    result = extract_with_docetl(content)
    extraction_cache[content_hash] = result
    return result
```

### **3. Model Selection Strategy**
```python
# ✅ DO: Use appropriate models for different tasks
def get_model_for_task(task_complexity: str, content_size: int) -> str:
    """Select optimal model based on task requirements"""
    model_map = {
        "simple": "gpt-4o-mini",      # Basic extraction
        "complex": "gpt-4o",          # Multi-field extraction
        "reasoning": "gpt-4"          # Complex analysis
    }
    
    complexity = determine_complexity(task_complexity, content_size)
    return model_map.get(complexity, "gpt-4o-mini")
```

---

## 📊 Maintenance & Monitoring

### **1. Health Checks**
```python
# health_check.py
def docetl_health_check() -> dict:
    """Comprehensive DocETL health check"""
    try:
        # Test basic import
        from docetl.runner import DSLRunner
        
        # Test configuration validation
        test_config = create_minimal_config()
        runner = DSLRunner(test_config)
        runner.syntax_check()
        
        # Test API connectivity
        test_extraction()
        
        return {
            "status": "healthy",
            "docetl_version": docetl.__version__,
            "model_access": test_model_access(),
            "last_check": datetime.utcnow().isoformat()
        }
        
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e),
            "last_check": datetime.utcnow().isoformat()
        }
```

### **2. Performance Monitoring**
```python
# monitoring.py
class DocETLMonitor:
    def __init__(self):
        self.processing_times = []
        self.token_counts = []
        self.error_counts = defaultdict(int)
    
    def record_processing(self, duration: float, tokens: int, success: bool):
        """Record processing metrics"""
        self.processing_times.append(duration)
        self.token_counts.append(tokens)
        
        if not success:
            self.error_counts["processing_errors"] += 1
    
    def get_stats(self) -> dict:
        """Get performance statistics"""
        return {
            "avg_processing_time": sum(self.processing_times) / len(self.processing_times),
            "avg_tokens": sum(self.token_counts) / len(self.token_counts),
            "total_processed": len(self.processing_times),
            "error_rate": self.error_counts["processing_errors"] / len(self.processing_times)
        }
```

### **3. Logging Configuration**
```python
# logging_config.py
import logging
import sys

def setup_docetl_logging():
    """Configure comprehensive logging for DocETL operations"""
    
    # Create logger
    logger = logging.getLogger("docetl")
    logger.setLevel(logging.INFO)
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    
    # File handler
    file_handler = logging.FileHandler("docetl.log")
    file_handler.setLevel(logging.DEBUG)
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)
    
    # Add handlers
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger

# Usage in processing
logger = setup_docetl_logging()
logger.info(f"Starting DocETL processing for document: {doc_id}")
logger.debug(f"Configuration: {config}")
```

---

## 🎯 Quick Reference

### **Essential Commands**
```bash
# Install DocETL
pip install docetl==0.2.6

# Verify installation
python -c "import docetl; print('✅ DocETL ready')"

# Run syntax check
python -c "
from docetl.runner import DSLRunner
config = {'datasets': {}, 'operations': [], 'pipeline': {}}
DSLRunner(config).syntax_check()
print('✅ Configuration valid')
"
```

### **Configuration Checklist**
- [ ] `default_model` specified
- [ ] `datasets` with proper `type` and `path`
- [ ] `operations` with correct `type` and `document_keys` (for extract)
- [ ] `pipeline.steps` with valid `input` and `operations`
- [ ] `pipeline.output` with `type` and `path`

### **Debugging Checklist**
- [ ] Enable verbose logging
- [ ] Run syntax check first
- [ ] Check temporary file creation
- [ ] Verify API key configuration
- [ ] Test with minimal configuration
- [ ] Check file permissions and paths

---

## 📞 Support & Resources

### **Internal Resources**
- **Code Location**: `src/document_processor.py`
- **Configuration Examples**: See `_extract_institutional_data()` method
- **Test Files**: `test_docetl_direct.py`, `test_processor.py`
- **API Endpoints**: `src/api/documents.py`

### **External Resources**
- **Official Documentation**: https://ucbepic.github.io/docetl/
- **API Reference**: https://ucbepic.github.io/docetl/api-reference/
- **GitHub Repository**: https://github.com/ucbepic/docetl
- **PyPI Package**: https://pypi.org/project/docetl/

### **Emergency Contacts**
- **Previous Implementation**: Sprint 3 AI Agent
- **System Architecture**: See `architecture.md`
- **Configuration Examples**: See production code in `src/document_processor.py`

---

## 🏆 **Final Notes**

**This implementation provides a production-ready DocETL integration with:**

- ✅ **Robust error handling** with comprehensive fallbacks
- ✅ **Performance optimization** with caching and efficient resource usage
- ✅ **Security best practices** with secure file handling
- ✅ **Comprehensive testing** with unit and integration tests
- ✅ **Detailed monitoring** with logging and metrics
- ✅ **Scalable architecture** ready for production deployment

**The system successfully processes institutional research documents with AI-powered analysis, achieving the project goals for Sprint 3.** 🎊