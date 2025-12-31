# 🚀 Setup Guide

## **✅ Sprint 1 Complete - Ready to Run!**

## **Quick Start (30 seconds)**
```bash
git clone https://github.com/YOUR_USERNAME/institutional-research-platform.git
cd institutional-research-platform
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn src.main:app --reload
# Open http://localhost:8000/docs
```

## **✅ What's Working Now**
- FastAPI server with full API
- SQLite database (no setup needed)
- Interactive API documentation
- Document CRUD operations
- Health monitoring endpoints

## **API Endpoints**
- `GET /` - API info
- `GET /health` - Health check
- `GET /api/v1/status` - System status
- `GET /api/v1/docs` - Interactive docs
- `POST /api/v1/documents` - Create document
- `GET /api/v1/documents` - List documents

## **Test It**
```bash
# Check API is running
curl http://localhost:8000/health

# Create a test document
curl -X POST http://localhost:8000/api/v1/documents \
  -H "Content-Type: application/json" \
  -d '{"filename": "test.pdf", "content": "Test content", "file_type": "pdf"}'

# List documents
curl http://localhost:8000/api/v1/documents
```

## **Next Steps**
- **Sprint 2**: Upgrade to PostgreSQL + Python 3.11
- **Sprint 3**: Add DocETL document processing
- **Sprint 4**: AI extraction and analysis

## **Current Stack**
- Python 3.9 (upgrading to 3.11 in Sprint 2)
- FastAPI + Uvicorn
- SQLite database
- SQLAlchemy ORM