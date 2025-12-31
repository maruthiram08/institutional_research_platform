# 🏗️ System Architecture

## **Overview**
Clean architecture for institutional research document processing platform.

## **Core Architecture**

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend       │    │   Database      │
│   (React)       │◄──►│   (FastAPI)     │◄──►│   (PostgreSQL)  │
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

## **Technology Stack**

### **Backend**
- **Framework**: FastAPI (async, type-safe)
- **Language**: Python 3.11+
- **Database**: PostgreSQL 16
- **Cache**: Redis
- **AI**: DocETL + OpenAI GPT-4o

### **Frontend** (Future)
- **Framework**: React + TypeScript
- **State**: Redux Toolkit
- **UI**: Tailwind CSS

## **Data Flow**

```
Document Upload → FastAPI → DocETL → PostgreSQL → API Response
     ↓              ↓         ↓           ↓           ↓
PDF/Word       Validate   Process    Store      JSON Result
```

## **Database Schema**

```sql
-- Core research data
CREATE TABLE documents (
    id SERIAL PRIMARY KEY,
    filename VARCHAR(255),
    content TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Extracted research data
CREATE TABLE research_data (
    id SERIAL PRIMARY KEY,
    document_id INTEGER REFERENCES documents(id),
    rating VARCHAR(50),
    price_target DECIMAL(10,2),
    commentary JSONB,
    quality_score DECIMAL(3,2)
);
```

## **API Structure**

```
POST /api/v1/documents/upload
GET  /api/v1/documents/{id}
GET  /api/v1/research/{document_id}
```

## **Security**
- JWT Authentication
- Environment-based config
- Input validation
- SQL injection prevention