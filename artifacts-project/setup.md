# 🚀 Setup Guide - Institutional Research Intelligence Platform

## **Overview**
This guide provides step-by-step instructions to set up the Institutional Research Intelligence Platform development environment. Follow these instructions carefully to ensure a smooth setup process.

---

## **Prerequisites**

### **System Requirements**
- **Operating System**: macOS 12+ / Ubuntu 20.04+ / Windows 10+ (with WSL2)
- **Memory**: 16GB RAM minimum (32GB recommended for development)
- **Storage**: 50GB free space minimum
- **Internet**: Stable connection for downloading dependencies and API access

### **Required Accounts**
- **OpenAI Account**: With API key and institutional billing tier
- **GitHub Account**: For version control and collaboration
- **Cloud Storage**: AWS S3 or equivalent for document storage (optional for local development)

---

## **Step 1: System Setup**

### **macOS Setup**
```bash
# Install Homebrew if not already installed
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install essential tools
brew install git curl wget
brew install pyenv postgresql@15 redis
brew install node npm

# Start PostgreSQL and Redis
brew services start postgresql@15
brew services start redis
```

### **Ubuntu Setup**
```bash
# Update system packages
sudo apt update && sudo apt upgrade -y

# Install essential tools
sudo apt install -y git curl wget build-essential
sudo apt install -y postgresql-15 postgresql-contrib-15
sudo apt install -y redis-server

# Install Node.js (NodeSource method)
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs

# Install Python development tools
sudo apt install -y python3-dev python3-pip python3-venv

# Start services
sudo systemctl start postgresql
sudo systemctl start redis-server
sudo systemctl enable postgresql
sudo systemctl enable redis-server
```

### **Windows Setup (WSL2)**
```powershell
# Enable WSL2 and install Ubuntu
wsl --install

# After restart, open Ubuntu WSL and follow Ubuntu setup instructions above
```

---

## **Step 2: Python Environment Setup**

### **Install pyenv (Python Version Manager)**
```bash
# macOS
curl https://pyenv.run | bash

# Add to shell profile
echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.zshrc
echo 'command -v pyenv >/dev/null || export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.zshrc
echo 'eval "$(pyenv init -)"' >> ~/.zshrc

# Restart shell
exec "$SHELL"
```

### **Install Python 3.11**
```bash
# Install Python 3.11.7 (latest stable)
pyenv install 3.11.7
pyenv global 3.11.7

# Verify installation
python --version  # Should show Python 3.11.7
```

### **Create Project Virtual Environment**
```bash
# Create project directory
mkdir -p ~/projects/institutional-research
cd ~/projects/institutional-research

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Upgrade pip
pip install --upgrade pip
```

---

## **Step 3: Database Setup**

### **PostgreSQL Configuration**
```bash
# Create database and user
sudo -u postgres psql

# In PostgreSQL prompt, run:
CREATE DATABASE institutional_research;
CREATE USER institutional_user WITH PASSWORD 'your_secure_password';
GRANT ALL PRIVILEGES ON DATABASE institutional_research TO institutional_user;
\q

# Test connection
psql -h localhost -U institutional_user -d institutional_research
```

### **Redis Configuration**
```bash
# Test Redis connection
redis-cli ping  # Should return PONG

# Set password for Redis (optional for development)
# Edit /usr/local/etc/redis.conf (macOS) or /etc/redis/redis.conf (Ubuntu)
# Add: requirepass your_redis_password
# Restart Redis service
```

---

## **Step 4: Project Setup**

### **Clone Repository**
```bash
# Clone the project repository (replace with actual repo URL)
git clone https://github.com/your-org/institutional-research-platform.git
cd institutional-research-platform

# Create feature branch
git checkout -b feature/your-feature-name
```

### **Install Python Dependencies**
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Install core dependencies
pip install -r requirements.txt

# Install development dependencies
pip install -r requirements-dev.txt
```

### **Core Dependencies List**
```
# requirements.txt
fastapi==0.115.0
uvicorn==0.24.0
sqlalchemy==2.0.23
psycopg2-binary==2.9.9
redis==5.0.1
pydantic==2.5.0
python-dotenv==1.0.0
python-multipart==0.0.6

# AI/ML Dependencies
docetl==0.8.0
openai==1.3.7
langchain==0.1.0

# Security & Authentication
pyjwt==2.8.0
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4

# Utilities
click==8.1.7
jinja2==3.1.2
aiofiles==23.2.1
httpx==0.25.2
```

---

## **Step 5: External Services Setup**

### **OpenAI API Setup**
1. **Create OpenAI Account**: https://platform.openai.com/
2. **Add Payment Method**: Set up institutional billing tier
3. **Generate API Key**: 
   - Go to API Keys section
   - Create new secret key
   - Copy and save securely
4. **Set Usage Limits**: Configure appropriate spending limits

### **Configure Environment Variables**
```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your configurations
nano .env
```

### **Environment Variables Template**
```env
# Application Settings
APP_NAME="Institutional Research Intelligence Platform"
APP_VERSION="0.1.0"
DEBUG=true
ENVIRONMENT="development"

# Database Configuration
DATABASE_URL="postgresql://institutional_user:your_password@localhost:5432/institutional_research"
REDIS_URL="redis://localhost:6379"

# OpenAI Configuration
OPENAI_API_KEY="sk-your-openai-api-key-here"
OPENAI_MODEL="gpt-4o"
OPENAI_MAX_TOKENS=4000
OPENAI_TEMPERATURE=0.1

# Security Settings
SECRET_KEY="your-super-secret-jwt-key-here"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30

# API Configuration
API_V1_PREFIX="/api/v1"
CORS_ORIGINS=["http://localhost:3000", "http://localhost:8080"]

# File Storage
MAX_FILE_SIZE=50000000  # 50MB
UPLOAD_DIR="uploads"
ALLOWED_EXTENSIONS=["pdf", "docx", "txt"]

# Processing Configuration
MAX_DOCUMENTS_PER_BATCH=10
PROCESSING_TIMEOUT=900  # 15 minutes
QUALITY_THRESHOLD=0.85

# Monitoring
ENABLE_METRICS=true
LOG_LEVEL="INFO"
```

---

## **Step 6: Database Migration**

### **Initialize Database Schema**
```bash
# Install Alembic for migrations
pip install alembic

# Initialize migrations
alembic init alembic

# Create initial migration
alembic revision --autogenerate -m "Initial schema"

# Apply migration
alembic upgrade head
```

### **Test Database Connection**
```bash
# Run database connection test
python scripts/test_database.py

# Expected output: Database connection successful!
```

---

## **Step 7: Development Tools Setup**

### **Install Development Tools**
```bash
# Code formatting and linting
pip install black==23.11.0
pip install flake8==6.1.0
pip install mypy==1.7.1

# Testing
pip install pytest==7.4.3
pip install pytest-asyncio==0.21.1
pip install pytest-cov==4.1.0

# Development utilities
pip install ipython==8.18.1
pip install pre-commit==3.5.0
```

### **Setup Pre-commit Hooks**
```bash
# Install pre-commit hooks
pre-commit install

# Run manually on all files
pre-commit run --all-files
```

### **Pre-commit Configuration** (`.pre-commit-config.yaml`)
```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.11.0
    hooks:
      - id: black
        language_version: python3.11

  - repo: https://github.com/pycqa/flake8
    rev: 6.1.0
    hooks:
      - id: flake8
        args: ['--max-line-length=88']

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.7.1
    hooks:
      - id: mypy
        additional_dependencies: [types-all]
```

---

## **Step 8: Frontend Setup (Optional)**

### **Node.js Setup**
```bash
# Install Node.js 18+ (if not already installed)
# Download from https://nodejs.org/ or use package manager

# Verify installation
node --version  # Should show v18.x.x or higher
npm --version
```

### **Frontend Dependencies**
```bash
# Navigate to frontend directory (if separate)
cd frontend

# Install dependencies
npm install

# Install additional packages
npm install axios react-router-dom @reduxjs/toolkit
npm install recharts tailwindcss
npm install @types/react @types/react-dom typescript
```

---

## **Step 9: Verification & Testing**

### **Run Basic Health Checks**
```bash
# Test Python environment
python -c "import fastapi, sqlalchemy, redis; print('✅ Core dependencies installed')"

# Test OpenAI API
python -c "import openai; openai.api_key='${OPENAI_API_KEY}'; print('✅ OpenAI API accessible')"

# Test database connection
python -c "from sqlalchemy import create_engine; engine = create_engine('${DATABASE_URL}'); engine.connect(); print('✅ Database accessible')"

# Test Redis connection
python -c "import redis; r = redis.from_url('${REDIS_URL}'); r.ping(); print('✅ Redis accessible')"
```

### **Run Unit Tests**
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_document_processing.py -v
```

---

## **Step 10: Development Server Setup**

### **Start Backend Server**
```bash
# Start FastAPI development server
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# Expected output:
# INFO:     Uvicorn running on http://0.0.0.0:8000
# INFO:     Press CTRL+C to quit
```

### **Start Frontend Development Server**
```bash
# Navigate to frontend directory
cd frontend

# Start development server
npm start

# Expected output:
# Local: http://localhost:3000
```

### **Access Application**
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Frontend**: http://localhost:3000 (if applicable)

---

## **Step 11: Sample Data & Testing**

### **Create Sample Data**
```bash
# Run sample data creation script
python scripts/create_sample_data.py

# This will create:
# - Sample institutional documents
# - Test user accounts
# - Sample analysis data
```

### **Test Document Upload**
```bash
# Use curl to test document upload
curl -X POST "http://localhost:8000/api/v1/documents/upload" \
  -H "Authorization: Bearer YOUR_TEST_TOKEN" \
  -F "file=@sample_document.pdf" \
  -F "institution=Test Institution"
```

---

## **Development Workflow**

### **Daily Development Routine**
```bash
# 1. Activate virtual environment
source venv/bin/activate

# 2. Pull latest changes
git pull origin develop

# 3. Install any new dependencies
pip install -r requirements.txt

# 4. Run database migrations
alembic upgrade head

# 5. Start development servers
# Terminal 1: Backend
uvicorn src.main:app --reload

# Terminal 2: Frontend (if applicable)
cd frontend && npm start
```

### **Code Quality Checks**
```bash
# Run before committing
black src/
flake8 src/
mypy src/
pytest

# Fix any issues before committing
```

---

## **Troubleshooting Common Issues**

### **PostgreSQL Connection Issues**
```bash
# Check PostgreSQL status
brew services list | grep postgresql  # macOS
sudo systemctl status postgresql     # Ubuntu

# Restart PostgreSQL
brew services restart postgresql@15  # macOS
sudo systemctl restart postgresql    # Ubuntu

# Check connection
psql -h localhost -U institutional_user -d institutional_research
```

### **Redis Connection Issues**
```bash
# Check Redis status
redis-cli ping

# Restart Redis
brew services restart redis  # macOS
sudo systemctl restart redis # Ubuntu
```

### **Python Package Issues**
```bash
# Clear pip cache
pip cache purge

# Reinstall packages
pip install --force-reinstall -r requirements.txt

# Check for conflicting packages
pip list | grep -i package_name
```

### **Port Conflicts**
```bash
# Find process using port 8000
lsof -i :8000

# Kill process if necessary
kill -9 <PID>
```

---

## **Getting Help**

### **Documentation**
- Check `docs/` directory for detailed documentation
- Review API documentation at `http://localhost:8000/docs`
- Consult architecture documentation in `architecture.md`

### **Support Channels**
- Create GitHub issue for bugs or feature requests
- Contact development team via Slack/Teams
- Check troubleshooting section above for common issues

---

## **Next Steps**

1. **Verify Setup**: Complete all verification steps above
2. **Explore Codebase**: Familiarize yourself with project structure
3. **Run Sample Analysis**: Process a sample document to test functionality
4. **Join Development**: Pick up tasks from current sprint backlog
5. **Stay Updated**: Regularly pull latest changes and update dependencies

---

**🎉 Congratulations! Your development environment is now ready for institutional-grade research intelligence platform development.**