# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Klyx** is a full-stack financial planning and stock analysis platform for the Indian market (NSE/BSE).

**Repository:** https://github.com/maruthiram08/klyx-new
**Current Branch:** feature/research-reports

### Core Features

1. **Portfolio Management** - Track stocks with cloud sync (JWT auth required)
2. **Stock Screener** - Filter 2,200+ stocks using 8 preset strategies or custom criteria
3. **Debt Optimizer** - Strategic debt payoff planning with multiple methods
4. **AI Research Assistant (Ask Klyx)** - Generate comprehensive equity research reports

## Technology Stack

### Frontend
- **Framework:** Next.js 16.1.1 (App Router)
- **UI Library:** React 19.2.3
- **Styling:** Tailwind CSS 4
- **State Management:** TanStack Query 5.90.13 (React Query)
- **Performance:** TanStack Virtual 3.13.13 (virtualized scrolling for 2,200+ stocks)
- **Charts:** Recharts 3.6.0
- **Icons:** Lucide React 0.562.0
- **Language:** TypeScript 5

### Backend
- **Framework:** Flask with WSGI-to-ASGI wrapper (asgiref)
- **Production Server:** Uvicorn (high concurrency)
- **Database ORM:** Flask-SQLAlchemy
- **Authentication:** Flask-JWT-Extended (access: 1h, refresh: 30d)
- **Password Hashing:** Flask-Bcrypt
- **Rate Limiting:** Flask-Limiter
- **Caching:** Flask-Caching + Redis (Upstash)
- **Background Jobs:** Celery 5.3.4 + Redis 5.0.1
- **AI/LLM:** FastAPI + LangChain + OpenAI/Gemini
- **Data Processing:** Pandas, yfinance, BeautifulSoup
- **Language:** Python 3.9+

### Database
- **Development:** SQLite (`backend/database/stocks.db`)
- **Production:** PostgreSQL (Vercel Postgres/Neon)
- **Connection Pooling:** psycopg2 ThreadedConnectionPool (min=2, max=20)
- **Stability Features:** `pool_pre_ping=True`, `pool_recycle=300s` to prevent SSL errors

## Development Commands

### Frontend
```bash
cd frontend

# Install dependencies
npm install

# Development server (http://localhost:3000)
npm run dev

# Production build
npm run build

# Start production server
npm start

# Lint
npm run lint

# Tests
npm test
```

### Backend
```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Start development server (http://localhost:5001)
# Option 1: Auto-kill port conflicts
./start.sh

# Option 2: Manual start
python app.py

# Initialize stock database (required for screener)
python database/stock_populator.py

# Run migrations (add new columns)
# Use worker endpoint: POST /worker/migrate

# Background worker (for long-running tasks)
python worker_app.py

# Celery worker (async task processing)
celery -A celery_app worker --loglevel=info --concurrency=2

# Run tests
python -m pytest tests/ -v
```

## Architecture

### Project Structure
```
/
├── frontend/              # Next.js app (Vercel)
│   ├── app/              # Next.js App Router pages
│   │   ├── page.tsx                    # Landing page (public)
│   │   ├── login/page.tsx              # Authentication
│   │   ├── signup/page.tsx
│   │   ├── dashboard/page.tsx          # Dashboard hub
│   │   ├── portfolio/page.tsx          # User portfolio
│   │   ├── stocks/page.tsx             # Browse all stocks
│   │   ├── stock/[code]/page.tsx       # Stock details
│   │   ├── screener/page.tsx           # Stock screener
│   │   ├── debt-optimizer/page.tsx     # Debt planning
│   │   └── ask-klyx/page.tsx           # AI assistant
│   ├── components/       # React components
│   │   ├── ui/                         # Atoms (Button, Input, etc.)
│   │   ├── molecules/                  # Feature cards, forms
│   │   ├── organisms/                  # Header, Sidebar, Hero
│   │   ├── debt-optimizer/             # Debt-specific components
│   │   ├── screener/                   # Screener components
│   │   └── ai/                         # AI chat components
│   ├── hooks/            # Custom hooks
│   ├── contexts/         # AuthContext
│   ├── api.ts            # API client
│   └── types.ts          # TypeScript types
├── backend/              # Flask API (Render)
│   ├── app.py                          # Main Flask app
│   ├── worker_app.py                   # Background worker
│   ├── models.py                       # SQLAlchemy models
│   ├── auth.py                         # JWT auth routes
│   ├── portfolio_routes.py             # Portfolio endpoints
│   ├── debt_optimizer_routes.py        # Debt optimizer endpoints
│   ├── chat_routes.py                  # AI chat endpoints
│   ├── api/
│   │   └── database_routes.py          # Stock database management
│   ├── database/
│   │   ├── db_config.py                # Database configuration
│   │   ├── stock_populator.py          # Stock list fetcher
│   │   └── stocks.db                   # SQLite (development)
│   └── services/
│       ├── screener_db_service.py      # Database screener
│       ├── multi_source_data_service.py # Data enrichment
│       ├── score_service.py            # Composite scoring
│       └── llm_service.py              # AI report generation
└── render.yaml           # Render deployment config
```

### Database Models

**User** (`models.py`):
- `id` (UUID primary key)
- `email` (unique, indexed)
- `name`
- `password_hash` (bcrypt)
- `created_at`, `updated_at`

**UserPortfolio**:
- `id` (Integer primary key)
- `user_id` (FK → users)
- `stock_name` (String) - Uses stock name, not NSE code
- `added_at` (DateTime)
- Unique constraint: `(user_id, stock_name)`

**DebtScenario**:
- `id` (Integer primary key)
- `user_id` (FK → users)
- `name` (String)
- `debts` (JSON string)
- `monthly_budget` (Float)
- `is_current` (Boolean)
- `created_at`, `updated_at`
- Unique constraint: `(user_id, name)`

**ChatThread & ChatMessage**:
- For AI research conversations
- Thread has many messages (cascade delete)

**Stock** (in stocks database):
- 50+ fields including: fundamentals, technicals, ratios, scores
- Indexed on: sector, market_cap, pe_ttm, roe_annual_pct

## API Endpoints

### Base URLs
- **Development:** `http://localhost:5001/api`
- **Production:** Set via `NEXT_PUBLIC_API_URL` environment variable
- **AI Service:** Separate FastAPI at `/api/ai`

### Authentication (`/api/auth/*`)
All return JSON: `{"status": "success|error", "message": "...", "data": {...}}`

- `POST /api/auth/register` - Register new user (body: {email, password, name})
- `POST /api/auth/login` - Login (body: {email, password}) → returns access + refresh tokens
- `POST /api/auth/logout` - Logout (requires JWT)
- `GET /api/auth/me` - Get current user (requires JWT)
- `POST /api/auth/refresh` - Refresh access token (requires refresh token)

### Portfolio (`/api/portfolio*`)
All require JWT authentication.

- `GET /api/portfolio` - Get user's stocks (returns array of stock_name strings)
- `POST /api/portfolio/add` - Add stock (body: {stock_name})
- `POST /api/portfolio/remove` - Remove stock (body: {stock_name})

### Debt Optimizer (`/api/debt-optimizer/*`)
All require JWT authentication.

- `GET /api/debt-optimizer/current` - Get working scenario
- `PUT /api/debt-optimizer/current` - Save working scenario (auto-save, 500ms debounce)
- `DELETE /api/debt-optimizer/current` - Clear working scenario
- `GET /api/debt-optimizer/scenarios` - List all saved scenarios
- `POST /api/debt-optimizer/scenarios` - Create named scenario (body: {name, debts, monthlyBudget})
- `GET /api/debt-optimizer/scenarios/:id` - Get specific scenario
- `DELETE /api/debt-optimizer/scenarios/:id` - Delete scenario
- `POST /api/debt-optimizer/migrate` - One-time migration from localStorage

### Stock Database (`/api/database/*`)

- `POST /api/database/init` - Initialize database schema
- `POST /api/database/populate?exchange=NSE` - Populate stock list
- `POST /api/database/enrich` - Enrich stock data from multiple sources
- `GET /api/database/stats` - Database statistics
- `GET /api/database/stocks?limit=50&offset=0&sector=Financials&search=RELIANCE&min_quality=50` - List stocks (paginated, filterable)
- `POST /api/database/refresh` - Trigger data refresh
- `GET /api/database/sectors` - Sector breakdown

### Stock Screener (`/api/screener/*`)

- `GET /api/screener/presets` - List 8 preset strategies
- `GET /api/screener/preset/:name` - Apply preset (magic_formula, canslim, trendlyne_dvm, forecaster, value, quality, momentum, low_volatility)
- `GET /api/screener/filter` - Custom filter query

### Portfolio Analysis (`/api/*`)
Requires JWT authentication.

- `POST /api/upload` - Upload Excel files (multipart/form-data, key: `files[]`)
- `POST /api/process` - Run analysis pipeline (clean → enrich → insights)
- `GET /api/results` - Fetch analysis results
- `POST /api/clear` - Cleanup generated files
- `POST /api/use_sample` - Load test data
- `GET /api/verify_symbols` - Validate stock symbols
- `POST /api/submit_corrections` - Apply symbol corrections (body: {corrections: Record<string, string>})

### Background Worker (`/worker/*`)
For long-running tasks on Render.

- `GET /health` - Health check
- `POST /worker/migrate` - Run database migrations (safe to run multiple times)
- `POST /worker/enrich` - Enrich stock data
- `POST /worker/populate` - Populate stock list
- `POST /worker/refresh` - Refresh market data
- `POST /worker/sync-fundamentals` - Sync fundamental data

## Environment Variables

### Backend (`.env.local` at project root)
```bash
# Database (required for production)
POSTGRES_URL=postgresql://user:pass@host:port/dbname
USE_SQLITE=false                          # Force SQLite even if POSTGRES_URL exists

# Authentication (required)
JWT_SECRET_KEY=your-secret-key

# Caching & Background Jobs (optional)
REDIS_URL=rediss://default:password@upstash.io:port

# AI Features (optional)
OPENAI_API_KEY=sk-...
GOOGLE_API_KEY=...

# Data Sources (optional, improves quality)
ALPHA_VANTAGE_API_KEY=...

# Worker API (for cron jobs)
WORKER_API_KEY=...
```

### Frontend (`.env.local`)
```bash
NEXT_PUBLIC_API_URL=https://klyx-backend.onrender.com
NEXT_PUBLIC_AI_API_URL=https://klyx-ai.onrender.com
```

## Database Configuration

### Dual-Mode Design
The application automatically detects and uses the appropriate database:

**Development (SQLite):**
- Used when `POSTGRES_URL` is not set OR `USE_SQLITE=true`
- Database file: `backend/database/stocks.db`
- No external dependencies required

**Production (PostgreSQL):**
- Used when `POSTGRES_URL` is set and `USE_SQLITE != true`
- Connection pooling with psycopg2
- Pre-ping health checks prevent stale connections
- Pool recycling every 300s prevents SSL timeout errors

### Database Initialization
```bash
# Initialize schema (creates tables if they don't exist)
curl -X POST http://localhost:5001/api/database/init

# Populate with stock list (takes 15-30 minutes for 2,200+ stocks)
curl -X POST http://localhost:5001/api/database/populate

# Enrich with fundamental data
curl -X POST http://localhost:5001/api/database/enrich
```

## Deployment

### Render (Backend)
Configured in `render.yaml`:

1. **klyx-backend** (Flask API)
   - Start: `gunicorn app:app --bind 0.0.0.0:$PORT`
   - Health: `/health`

2. **klyx-ai** (FastAPI AI Service)
   - Start: `uvicorn ai_api:app --host 0.0.0.0 --port $PORT`
   - Health: `/api/ai/health`

3. **klyx-worker** (Background Jobs)
   - Start: `python worker_app.py`
   - HTTP endpoints for async tasks

4. **klyx-celery-worker** (Async Queue)
   - Start: `celery -A celery_app worker --loglevel=info --concurrency=2`

5. **daily-market-sync** (Cron Job)
   - Schedule: `0 1 * * *` (1 AM UTC daily)
   - Triggers market data refresh

### Vercel (Frontend)
- Auto-deploys from `main` branch
- Next.js rewrites proxy `/api/*` to backend
- Environment variables configured in Vercel dashboard

## Important Implementation Details

### Stock Identifier Strategy
- **Portfolio uses Stock Name** (not NSE Code) as primary identifier
  - Reason: More human-readable, matches Excel uploads
  - Example: "Reliance Industries Ltd." vs "RELIANCE"
- **Database stores NSE Code** for lookups and screener
  - Normalized format: "RELIANCE.NS" with .NS suffix

### Data Quality & Enrichment
- Multi-source data service fetches from 4 sources: NSE, Yahoo Finance, MoneyControl, Alpha Vantage
- Data quality scoring (0-100%) tracks completeness
- Smart fallback chain with retry logic
- Parallel fetching with ThreadPoolExecutor (3x faster)

### Frontend Performance
- Virtual scrolling for 2,200+ stock lists (TanStack Virtual)
- TanStack Query with 5-minute cache + stale-while-revalidate
- Server Components for Dashboard and StockDetails (fresh data)
- Dynamic imports for ChatAssistant (code splitting)
- Image optimization via next/image

### Backend Performance
- Database connection pooling (2-20 connections)
- Redis caching (server-side)
- Rate limiting: 1000/hour, 100/minute per IP
- Security headers on all responses
- ASGI wrapper for high-concurrency production server

### CORS Configuration
Allowed origins in `app.py`:
- `http://localhost:3000`
- `http://127.0.0.1:3000`
- `https://projectklyx.vercel.app`
- `https://*.vercel.app`

### File Upload Strategy
- Portfolio analysis accepts Excel/CSV files via `/api/upload`
- Files are processed immediately to database (not stored on filesystem)
- Stocks are added to `UserPortfolio` table for authenticated user
- Test files (prefixed with `test_`) are preserved, others can be cleared via `/api/clear`

## Common Development Tasks

### Adding a New API Endpoint
1. Create route in appropriate file (`auth.py`, `portfolio_routes.py`, etc.)
2. Add JWT protection: `@jwt_required()` or `@jwt_required(optional=True)`
3. Use standard response format: `{"status": "success|error", "message": "...", "data": {...}}`
4. Add rate limiting if needed: `@limiter.limit("10 per minute")`
5. Register blueprint in `app.py` if new file

### Adding a New Database Model
1. Define model in `models.py` using SQLAlchemy
2. Add relationships (foreign keys, back_populates)
3. Create `to_dict()` method for JSON serialization
4. Run database migration (auto with `db.create_all()` or manual SQL)
5. Add indexes for frequently queried fields

### Adding a New Screener Preset
1. Edit `backend/services/screener_db_service.py`
2. Add preset definition to `PRESETS` dictionary
3. Define filters (min/max values for metrics)
4. Update frontend: `frontend/app/screener/page.tsx`

### Debugging Database Issues
```bash
# Check which database is active
cd backend && python -c "from database.db_config import db_config; print('PostgreSQL' if db_config.is_production else 'SQLite')"

# View connection pool status (PostgreSQL only)
# Check logs for "✓ Database connection pool initialized"

# Force SQLite even with POSTGRES_URL set
export USE_SQLITE=true
python app.py
```

### Killing Port Conflicts
```bash
# Backend (port 5001)
cd backend && ./start.sh

# Or manually:
lsof -ti:5001 | xargs kill -9
python app.py
```

## Known Issues & Gotchas

1. **Port 5001 conflicts:** Use `./start.sh` which auto-kills conflicts before starting
2. **Database initialization required:** Run `POST /api/database/init` then `/api/database/populate` before using screener (one-time, 15-30 min)
3. **Stock screener requires database:** Cannot use screener without populating stock database first
4. **SSL connection errors:** Resolved with `pool_pre_ping` and `pool_recycle=300s` in db_config.py
5. **Token expiry:** Access tokens expire after 1 hour, use refresh token endpoint to get new access token
6. **File uploads:** Portfolio analysis (`/api/upload`) now adds stocks to database, not just filesystem

## Testing

### Backend Tests
```bash
cd backend

# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_screener.py -v

# Test API endpoints
python test_api.py
```

### Frontend Tests
```bash
cd frontend

# Run all tests
npm test

# Run with coverage
npm test -- --coverage

# Run in watch mode
npm test -- --watch
```

## Preset Screener Strategies

The screener includes 8 built-in strategies:

1. **Magic Formula** - ROCE + Earnings Yield (Joel Greenblatt)
2. **CANSLIM Growth** - EPS Growth + Relative Strength (William O'Neil)
3. **Trendlyne DVM** - Durability + Valuation + Momentum scores
4. **Forecaster** - Analyst ratings, price targets, recommendation consensus
5. **Value** - Low PE, PB ratios
6. **Quality** - High ROCE, ROE
7. **Momentum** - Price trends + technical indicators
8. **Low Volatility** - Beta < 0.9, stable stocks

## Security Best Practices

- JWT tokens stored in localStorage (frontend)
- Passwords hashed with bcrypt (cost factor 12)
- Rate limiting on all endpoints (1000/hour, 100/min)
- Input sanitization on search queries (regex validation)
- CORS restricted to known origins
- Security headers: X-Content-Type-Options, X-Frame-Options, X-XSS-Protection
- SQL injection prevention via parameterized queries (SQLAlchemy ORM)

## Future Roadmap

From `backlog.md` (as of Dec 29, 2025):

**P2 - Medium Priority:**
- Saved screeners (user filter configurations)
- Watchlists (track stocks without analysis)
- Authentication refactor (move to HTTP-only cookies for SSR)

**P3 - Low Priority:**
- Test coverage (target >80%)
- Structured logging framework
- API versioning (`/api/v1/*`)
- Request validation (Pydantic/Marshmallow)
- Enhanced export (PDF/Excel with charts)
- Market heatmaps
- Alert system (email/SMS)
- Backtesting
- Dark mode
- Mobile responsiveness
- Multi-language support

**In Progress:**
- Research Reports (AI-generated equity research) - `feature/research-reports` branch
