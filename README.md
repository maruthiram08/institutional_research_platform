# 🏛️ Research Intelligence Platform

AI-powered document processing for institutional research.

## **✅ Sprint 1 Complete - Environment Ready!**

## **Quick Start**
```bash
git clone https://github.com/YOUR_USERNAME/institutional-research-platform.git
cd institutional-research-platform
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn src.main:app --reload
# Open http://localhost:8000/docs
```

## **What It Does**
- Upload research documents (PDF/DOCX)
- Extract ratings, price targets, commentary
- 90%+ accuracy vs manual analysis
- 15-minute processing time

## **✅ Working Now**
- FastAPI server running on port 8000
- SQLite database with document storage
- API documentation at `/docs`
- Health check at `/health`
- Basic document CRUD operations

## **Docs**
- [setup.md](setup.md) - Get started
- [sprintplan.md](sprintplan.md) - Development plan
- [architecture.md](architecture.md) - How it works
- [progress.md](progress.md) - Current status

## **Stack**
- **Backend**: FastAPI + Python 3.9
- **Database**: SQLite (PostgreSQL planned)
- **AI**: OpenAI GPT-4o (planned)
- **Processing**: PDF/DOCX → Structured JSON

## **Status**
✅ Sprint 1: Environment setup COMPLETE
🔄 Sprint 2: Database upgrade to PostgreSQL
⏳ Sprint 3: DocETL integration (needs Python 3.11)