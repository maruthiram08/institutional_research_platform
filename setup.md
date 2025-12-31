# 🚀 Setup Guide

## **Quick Start**

### 1. Install Python 3.11+
```bash
# macOS
brew install python@3.11

# Ubuntu
sudo apt update && sudo apt install python3.11 python3.11-venv
```

### 2. Install PostgreSQL
```bash
# macOS
brew install postgresql@15
brew services start postgresql@15

# Ubuntu
sudo apt install postgresql-15
sudo systemctl start postgresql
```

### 3. Set Up Database
```bash
sudo -u postgres psql
CREATE DATABASE institutional_research;
CREATE USER research_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE institutional_research TO research_user;
\q
```

### 4. Get OpenAI API Key
1. Go to https://platform.openai.com/
2. Create API key with billing enabled
3. Copy the key for step 6

### 5. Set Up Project
```bash
# Clone your repository
git clone https://github.com/YOUR_USERNAME/institutional-research-platform.git
cd institutional-research-platform

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate  # macOS/Linux
# or venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### 6. Configure Environment
```bash
cp .env.example .env
# Edit .env with your database and OpenAI credentials
```

### 7. Test Installation
```bash
python -c "import fastapi, docetl, openai; print('✅ Setup complete')"
```

## **Next Steps**
- Run database migrations
- Start development server
- Test document upload
- Begin Sprint 1 development

## **Troubleshooting**
- **PostgreSQL won't start**: Check if port 5432 is available
- **OpenAI error**: Verify API key and billing setup
- **Import errors**: Ensure virtual environment is activated