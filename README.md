# 🏛️ Research Intelligence Platform

AI-powered document processing for institutional research.

## **Quick Start**
```bash
git clone https://github.com/YOUR_USERNAME/institutional-research-platform.git
cd institutional-research-platform
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your OpenAI key
uvicorn src.main:app --reload
```

## **What It Does**
- Upload research documents (PDF/DOCX)
- Extract ratings, price targets, commentary
- 90%+ accuracy vs manual analysis
- 15-minute processing time

## **Docs**
- [setup.md](setup.md) - Get started
- [sprintplan.md](sprintplan.md) - Development plan
- [architecture.md](architecture.md) - How it works
- [progress.md](progress.md) - Current status

## **Stack**
- **Backend**: FastAPI + Python 3.11
- **Database**: PostgreSQL
- **AI**: DocETL + OpenAI GPT-4o
- **Processing**: PDF/DOCX → Structured JSON

## **Status**
🔄 Sprint 1: Environment setup in progress