# 🏗️ System Architecture

## **✅ Current Architecture (Sprint 1)**

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   FastAPI       │◄──►│   SQLite        │    │   API Docs      │
│   (Python 3.9)  │    │   Database      │    │   (Swagger)     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## **✅ Working Components**
- **FastAPI Server**: Running on port 8000
- **SQLite Database**: Document storage working
- **SQLAlchemy ORM**: Database operations
- **API Endpoints**: Full CRUD operations
- **Health Monitoring**: Status and health checks

## **✅ API Endpoints**
```
GET  /                    - API info
GET  /health              - Health check  
GET  /api/v1/status       - System status with DB connection
GET  /api/v1/documents    - List documents
POST /api/v1/documents    - Create document
GET  /api/v1/docs         - Interactive documentation
```

## **🔄 Next Architecture (Sprint 2)**
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   FastAPI       │◄──►│   PostgreSQL    │    │   Redis         │
│   (Python 3.11) │    │   Database      │    │   Cache         │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │   DocETL        │
                       │   (AI Pipeline) │
                       └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │   OpenAI        │
                       │   (GPT-4o)      │
                       └─────────────────┘
```