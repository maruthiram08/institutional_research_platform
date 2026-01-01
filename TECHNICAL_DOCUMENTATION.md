# Technical Documentation - Institutional Research Platform

## 🏗️ Architecture Overview

### System Architecture
```
┌─────────────────────────────────────────────────────────────────┐
│                     Frontend (Next.js 14)                       │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐│
│  │  Dashboard  │ │  Documents  │ │  Analysis   │ │  Settings   ││
│  └──────┬──────┘ └──────┬──────┘ └──────┬──────┘ └──────┬──────┘│
│         │               │               │               │      │
│         └───────────────┴───────────────┴───────────────┘      │
│                            React Query                          │
│                            API Client                           │
└─────────────────────────────┬───────────────────────────────────┘
                              │
                              │ HTTP/REST
                              │
┌─────────────────────────────┴───────────────────────────────────┐
│                     Backend (FastAPI + DocETL)                  │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐│
│  │  Documents  │ │  Analysis   │ │   Health    │ │   Upload    ││
│  │    API      │ │    API      │ │   Check     │ │   Service   ││
│  └──────┬──────┘ └──────┬──────┘ └──────┬──────┘ └──────┬──────┘│
│         │               │               │               │      │
│         └───────────────┴───────────────┴───────────────┘      │
│                          DocETL Pipeline                        │
│                          SQLite Database                        │
└─────────────────────────────────────────────────────────────────┘
```

### Technology Stack

#### Frontend
- **Framework**: Next.js 14 with App Router
- **Language**: TypeScript
- **Styling**: Custom CSS (institutional design system)
- **State Management**: React Query
- **UI Components**: Custom components with Radix UI primitives
- **Icons**: Lucide React
- **Fonts**: Inter, Roboto, JetBrains Mono

#### Backend
- **Framework**: FastAPI (Python 3.12)
- **Processing Engine**: DocETL for document analysis
- **Database**: SQLite with PostgreSQL fallback
- **AI/ML**: OpenAI GPT models for document extraction
- **File Processing**: PDF, DOCX, DOC support
- **API**: RESTful with automatic OpenAPI documentation

## 🚀 Quick Start Guide

### Prerequisites
```bash
# Frontend requirements
Node.js >= 18.0.0
npm >= 9.0.0

# Backend requirements  
Python >= 3.11
pip >= 23.0
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
# Server runs on http://localhost:3004
```

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python main.py
# Server runs on http://localhost:8001
```

## 📁 Project Structure

```
institutional-research-platform/
├── frontend/                    # Next.js 14 frontend
│   ├── src/
│   │   ├── app/                 # App Router pages
│   │   │   ├── page.tsx         # Homepage
│   │   │   ├── dashboard/       # Executive dashboard
│   │   │   ├── documents/       # Document management
│   │   │   ├── analysis/        # Analysis workbench
│   │   │   ├── settings/        # Configuration
│   │   │   └── layout.tsx       # Root layout
│   │   ├── components/          # React components
│   │   │   ├── ui/              # Base UI components
│   │   │   ├── dashboard/       # Dashboard components
│   │   │   ├── documents/       # Document components
│   │   │   ├── analysis/        # Analysis components
│   │   │   └── layout/          # Layout components
│   │   ├── lib/                 # Utilities
│   │   └── hooks/               # Custom hooks
│   ├── public/                  # Static assets
│   └── package.json
├── backend/                     # FastAPI backend
│   ├── main.py                  # FastAPI application
│   ├── api/                     # API routes
│   ├── services/                # Business logic
│   ├── database/                # Database models
│   └── requirements.txt
├── scripts/                     # Utility scripts
├── docs/                        # Documentation
└── README.md
```

## 🔧 Frontend Technical Details

### Component Architecture
```
Components/
├── ui/                          # Base UI components
│   ├── button.tsx              # Button component
│   ├── card.tsx                # Card component
│   ├── badge.tsx               # Badge component
│   └── ...                     # Other UI primitives
├── dashboard/                   # Dashboard components
│   ├── ExecutiveDashboard.tsx  # Main dashboard
│   └── MetricCard.tsx          # Metric display cards
├── documents/                   # Document components
│   ├── DocumentManager.tsx     # Document management
│   ├── DocumentUpload.tsx      # File upload interface
│   └── DocumentResults.tsx     # Analysis results
├── analysis/                    # Analysis components
│   ├── AnalysisDashboard.tsx   # Analysis overview
│   └── AnalysisWorkbench.tsx   # Analysis tools
└── layout/                      # Layout components
    ├── navigation.tsx          # Navigation bar
    └── footer.tsx              # Footer component
```

### State Management
- **React Query**: For server state management
- **API Client**: Custom API client in `/lib/api.ts`
- **Hooks**: Custom hooks in `/hooks/` directory

### Styling System
- **Custom CSS**: Institutional design system
- **Color Palette**: Professional blue and gray scheme
- **Typography**: Inter font family with system fallbacks
- **Responsive**: Mobile-first approach

### Key Features
1. **Document Upload**: Drag & drop interface with progress tracking
2. **Analysis Dashboard**: Real-time metrics and visualizations
3. **Responsive Design**: Works on desktop, tablet, and mobile
4. **Accessibility**: ARIA labels and keyboard navigation

## ⚙️ Backend Technical Details

### API Endpoints
```
# Document Management
POST   /api/v1/documents/upload        # Upload document
GET    /api/v1/documents/              # List documents
GET    /api/v1/documents/{id}          # Get document details
DELETE /api/v1/documents/{id}          # Delete document

# Analysis
GET    /api/v1/analysis/{document_id}  # Get analysis results
GET    /api/v1/dashboard/metrics       # Get dashboard metrics
GET    /api/v1/analysis/sentiment      # Get sentiment analysis
GET    /api/v1/analysis/risk          # Get risk assessment

# Health & Utilities
GET    /health                        # Health check
GET    /api/v1/documents/upload/formats # Supported formats
```

### Document Processing Pipeline
```
1. File Upload → Validation → Storage
2. Document Scan → Text Extraction
3. AI Analysis → DocETL Pipeline
   ├── Sentiment Analysis
   ├── Risk Assessment  
   ├── Key Topic Extraction
   └── Investment Insights
4. Results Storage → API Response
```

### Database Schema
```sql
-- Documents table
CREATE TABLE documents (
    id TEXT PRIMARY KEY,
    document_id TEXT UNIQUE,
    filename TEXT NOT NULL,
    file_path TEXT NOT NULL,
    file_size INTEGER NOT NULL,
    file_type TEXT NOT NULL,
    content TEXT,
    status TEXT NOT NULL,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    processing_started_at TIMESTAMP,
    processing_completed_at TIMESTAMP
);

-- Analysis results table
CREATE TABLE analysis_results (
    id TEXT PRIMARY KEY,
    document_id TEXT REFERENCES documents(document_id),
    sentiment_analysis JSON,
    risk_assessment JSON,
    key_insights JSON,
    extracted_topics JSON,
    processing_time REAL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 🎨 Design System

### Color Palette
```css
/* Institutional Colors */
--institutional-blue: #1e40af;
--institutional-blue-dark: #1e3a8a;
--professional-gray: #6b7280;
--professional-gray-light: #f3f4f6;

/* Status Colors */
--success: #16a34a;
--warning: #ea580c;
--error: #dc2620;
```

### Typography
```css
/* Font Families */
font-family: 'Inter', system-ui, sans-serif;
font-family: 'Roboto', system-ui, sans-serif;  
font-family: 'JetBrains Mono', monospace;

/* Font Sizes */
--text-xs: 0.75rem;
--text-sm: 0.875rem;
--text-base: 1rem;
--text-lg: 1.125rem;
--text-xl: 1.25rem;
--text-2xl: 1.5rem;
--text-3xl: 1.875rem;
```

### Component Patterns
```typescript
// Button variants
<Button variant="primary">Primary Action</Button>
<Button variant="secondary">Secondary Action</Button>
<Button variant="outline">Outline Style</Button>

// Card layouts
<Card>
  <CardHeader>
    <CardTitle>Title</CardTitle>
    <CardDescription>Description</CardDescription>
  </CardHeader>
  <CardContent>
    {/* Content */}
  </CardContent>
</Card>

// Badge variants
<Badge variant="success">Success</Badge>
<Badge variant="warning">Warning</Badge>
<Badge variant="destructive">Error</Badge>
```

## 🔍 Testing

### Frontend Testing
```bash
# Unit tests
npm test

# Development server
npm run dev

# Build test
npm run build

# Type checking
npm run type-check

# Linting
npm run lint
```

### Backend Testing
```bash
# Run tests
python -m pytest tests/

# Start development server
python main.py

# API documentation
# Visit http://localhost:8001/docs
```

### Integration Testing
```bash
# Test document upload
curl -X POST http://localhost:8001/api/v1/documents/upload \
  -F "file=@document.pdf"

# Test analysis retrieval
curl http://localhost:8001/api/v1/analysis/{document_id}

# Test dashboard metrics
curl http://localhost:8001/api/v1/dashboard/metrics
```

## 🚀 Deployment

### Frontend Deployment (Vercel)
```bash
# Build for production
npm run build

# Deploy to Vercel
vercel --prod
```

### Backend Deployment
```bash
# Environment variables
export DATABASE_URL="sqlite:///./research.db"
export OPENAI_API_KEY="your-api-key"
export SECRET_KEY="your-secret-key"

# Start production server
uvicorn main:app --host 0.0.0.0 --port 8001
```

### Docker Deployment
```dockerfile
# Frontend Dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build
EXPOSE 3000
CMD ["npm", "start"]

# Backend Dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8001
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
```

## 📊 Performance Metrics

### Frontend Performance
- **Build Time**: ~30-60 seconds (optimized)
- **Bundle Size**: ~200KB (gzipped)
- **Lighthouse Score**: 90+ (accessibility, performance)
- **First Load**: <3 seconds

### Backend Performance
- **API Response Time**: <200ms (average)
- **Document Processing**: ~30-60 seconds per document
- **Database Queries**: <100ms
- **Concurrent Users**: 100+ supported

## 🔧 Configuration

### Environment Variables
```bash
# Frontend
NEXT_PUBLIC_API_URL=http://localhost:8001
NEXT_PUBLIC_APP_NAME="Institutional Research Platform"

# Backend
DATABASE_URL=sqlite:///./research.db
OPENAI_API_KEY=your-openai-api-key
SECRET_KEY=your-secret-key
DEBUG=true
LOG_LEVEL=INFO
```

### Feature Flags
```typescript
// Frontend configuration
const config = {
  features: {
    documentUpload: true,
    advancedAnalysis: true,
    exportFunctionality: true,
    realTimeUpdates: false,
  },
  limits: {
    maxFileSize: 50 * 1024 * 1024, // 50MB
    maxDocumentsPerUser: 1000,
    processingTimeout: 300000, // 5 minutes
  }
}
```

## 🔒 Security

### Frontend Security
- **Input Validation**: Client-side validation
- **XSS Protection**: React built-in protection
- **CSP Headers**: Content Security Policy
- **HTTPS**: SSL/TLS encryption

### Backend Security
- **Authentication**: JWT tokens
- **Authorization**: Role-based access control
- **Input Sanitization**: Server-side validation
- **Rate Limiting**: API rate limiting
- **File Validation**: Type and size validation

## 🐛 Troubleshooting

### Common Issues

#### Frontend Build Failures
```bash
# Clear cache
rm -rf .next node_modules package-lock.json
npm install
npm run build

# Check TypeScript errors
npm run type-check
```

#### Backend Connection Issues
```bash
# Check if backend is running
curl http://localhost:8001/health

# Check database connection
python -c "from database_manager import check_connection; check_connection()"

# Check OpenAI API key
echo $OPENAI_API_KEY
```

#### Document Processing Errors
```bash
# Check file formats
file document.pdf

# Check file size
ls -lh document.pdf

# Check processing logs
tail -f logs/processing.log
```

## 📞 Support

### Getting Help
1. **Check Documentation**: Review this technical documentation
2. **Check Logs**: Examine application logs for errors
3. **Test Components**: Use health check endpoints
4. **File Issues**: Report bugs with detailed reproduction steps

### Health Checks
```bash
# Frontend health
curl http://localhost:3004/health

# Backend health  
curl http://localhost:8001/health

# Database health
curl http://localhost:8001/api/v1/health/database
```

---

**Last Updated**: December 31, 2024  
**Version**: 1.0.0  
**Status**: ✅ Production Ready