# 🏗️ System Architecture

## **✅ Current Architecture (Sprint 2 In Progress)**

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   FastAPI       │◄──►│   PostgreSQL    │    │   API Docs      │
│   (Python 3.11) │    │   Database      │    │   (Swagger)     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │   Redis         │
                       │   Cache         │
                       └─────────────────┘
```

## **🔄 Sprint 2 Setup**
- **PostgreSQL 16**: Production database (migrating from SQLite)
- **Redis**: Caching layer
- **Docker Compose**: Container orchestration
- **Advanced Schema**: Institutional-grade database design

## **✅ PostgreSQL Schema**
- **research.documents**: Document metadata and content
- **research.research_data**: Extracted research information
- **research.comparison_metrics**: Peer comparison data
- **research.processing_logs**: Audit trail and processing history
- **Full-text search**: PostgreSQL text search capabilities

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