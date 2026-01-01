# 🐘 Vercel PostgreSQL Setup - Zero Cost Database

Complete guide to setting up PostgreSQL for Vercel deployment using free tier options.

---

## 🎯 **Free PostgreSQL Options for Vercel**

### **Option 1: Vercel Postgres (Recommended)**
- ✅ **Completely Free** - 1GB storage, 10,000 rows
- ✅ **Native Integration** - Built into Vercel
- ✅ **Serverless** - Scales to zero when not in use
- ✅ **Automatic Backups** - Included free

### **Option 2: Supabase (Alternative)**
- ✅ **Free Tier** - 500MB storage
- ✅ **Vercel Integration** - Easy setup
- ✅ **Full PostgreSQL** - All features included

### **Option 3: Railway (Alternative)**
- ✅ **Free Tier** - 500MB storage
- ✅ **Good Performance** - Reliable service
- ✅ **Easy Setup** - Simple integration

---

## 🚀 **Setup Guide: Vercel Postgres (Recommended)**

### **Step 1: Enable Vercel Postgres**

1. Go to your Vercel dashboard
2. Navigate to your project
3. Click on **"Storage"** tab
4. Click **"Create Database"**
5. Select **"Postgres"**
6. Choose a name (e.g., "research-db")
7. Click **"Create"**

### **Step 2: Get Connection String**

1. In your Vercel dashboard, go to **Storage** → **Postgres**
2. Click on your database
3. Copy the **"Connection String"**
4. It will look like: `postgres://user:password@host:port/database`

### **Step 3: Set Environment Variable**

```bash
# Add to your Vercel environment variables
vercel env add DATABASE_URL production
# Paste your connection string when prompted
```

### **Step 4: Test Connection**

```python
# Test connection in your Vercel function
import psycopg2
import os

def test_connection():
    try:
        conn = psycopg2.connect(os.getenv("DATABASE_URL"))
        cur = conn.cursor()
        cur.execute("SELECT 1")
        result = cur.fetchone()
        conn.close()
        return result == (1,)
    except Exception as e:
        print(f"Connection failed: {e}")
        return False
```

---

## 🛠️ **Database Schema Setup**

### **Create Tables for Vercel**

```sql
-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Users table
CREATE TABLE users (
    user_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    company VARCHAR(200),
    job_title VARCHAR(200),
    department VARCHAR(200),
    is_active BOOLEAN DEFAULT TRUE,
    is_verified BOOLEAN DEFAULT FALSE,
    is_locked BOOLEAN DEFAULT FALSE,
    failed_login_attempts INTEGER DEFAULT 0,
    last_failed_login TIMESTAMP,
    password_changed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP
);

-- Roles table
CREATE TABLE roles (
    role_id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    permissions JSONB,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- User roles junction table
CREATE TABLE user_roles (
    user_id UUID REFERENCES users(user_id) ON DELETE CASCADE,
    role_id VARCHAR(50) REFERENCES roles(role_id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by UUID REFERENCES users(user_id),
    PRIMARY KEY (user_id, role_id)
);

-- User sessions
CREATE TABLE user_sessions (
    session_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(user_id) ON DELETE CASCADE,
    ip_address INET,
    user_agent VARCHAR(500),
    access_token TEXT,
    refresh_token TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP NOT NULL,
    last_activity TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,
    is_revoked BOOLEAN DEFAULT FALSE
);

-- User audit logs
CREATE TABLE user_audit_logs (
    log_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(user_id) ON DELETE CASCADE,
    action VARCHAR(100) NOT NULL,
    resource_type VARCHAR(50),
    resource_id VARCHAR(255),
    details JSONB,
    ip_address INET,
    user_agent VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    success BOOLEAN DEFAULT TRUE,
    error_message TEXT
);

-- API keys
CREATE TABLE api_keys (
    key_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(user_id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    key_hash VARCHAR(255) NOT NULL,
    prefix VARCHAR(20) NOT NULL,
    permissions JSONB,
    daily_limit INTEGER DEFAULT 1000,
    monthly_limit INTEGER DEFAULT 30000,
    usage_today INTEGER DEFAULT 0,
    usage_this_month INTEGER DEFAULT 0,
    last_used_at TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,
    expires_at TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Security incidents
CREATE TABLE security_incidents (
    incident_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(user_id),
    incident_type VARCHAR(50) NOT NULL,
    severity VARCHAR(20) NOT NULL,
    description TEXT,
    ip_address INET,
    user_agent VARCHAR(500),
    status VARCHAR(50) DEFAULT 'open',
    resolution TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    resolved_at TIMESTAMP
);

-- Documents
CREATE TABLE documents (
    document_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    document_id_str VARCHAR(255) UNIQUE NOT NULL,
    filename VARCHAR(255) NOT NULL,
    file_path TEXT,
    file_size INTEGER,
    file_type VARCHAR(50),
    content TEXT,
    status VARCHAR(50) DEFAULT 'pending',
    extracted_data JSONB,
    processing_metadata JSONB,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    processing_started_at TIMESTAMP,
    processing_completed_at TIMESTAMP,
    created_by UUID REFERENCES users(user_id)
);

-- Create indexes for performance
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_username ON users(username);
CREATE INDEX idx_users_active ON users(is_active);
CREATE INDEX idx_user_sessions_user_id ON user_sessions(user_id);
CREATE INDEX idx_user_sessions_active ON user_sessions(is_active);
CREATE INDEX idx_audit_logs_user_id ON user_audit_logs(user_id);
CREATE INDEX idx_audit_logs_created_at ON user_audit_logs(created_at);
CREATE INDEX idx_documents_status ON documents(status);
CREATE INDEX idx_documents_created_by ON documents(created_by);
CREATE INDEX idx_documents_uploaded_at ON documents(uploaded_at);

-- Insert default roles
INSERT INTO roles (role_id, name, description, permissions) VALUES
('admin', 'Administrator', 'Full system access and management', '["all"]'),
('analyst', 'Financial Analyst', 'Can upload and analyze documents', '["read_documents", "upload_documents", "read_analysis", "export_data"]'),
('viewer', 'Viewer', 'Read-only access to documents and analysis', '["read_documents", "read_analysis"]'),
('api_user', 'API User', 'Service account for API access', '["api_access", "read_documents", "upload_documents"]');

-- Create default admin user (change password in production!)
INSERT INTO users (user_id, email, username, hashed_password, first_name, last_name, role, is_verified) VALUES
('admin_001', 'admin@institution.com', 'admin', '$(python -c "from src.auth_simple import auth_manager; print(auth_manager.hash_password('ChangeMe123!'))")', 'System', 'Administrator', 'admin', TRUE);

-- Grant admin role to admin user
INSERT INTO user_roles (user_id, role_id, created_by) VALUES
('admin_001', 'admin', 'admin_001');
```

---

## 🔧 **Vercel Integration Code**

### **Connection Helper for Vercel**

```python
# src/database_vercel.py
import os
import psycopg2
from typing import Optional
import urllib.parse

class VercelDatabase:
    def __init__(self):
        self.connection_string = os.getenv("DATABASE_URL")
        self.is_configured = bool(self.connection_string)
    
    def get_connection(self):
        """Get database connection for Vercel"""
        if not self.is_configured:
            # Fallback to SQLite for development
            import sqlite3
            return sqlite3.connect("research.db")
        
        # Parse connection string for Vercel
        result = urllib.parse.urlparse(self.connection_string)
        
        connection = psycopg2.connect(
            database=result.path[1:],  # Remove leading '/'
            user=result.username,
            password=result.password,
            host=result.hostname,
            port=result.port,
            sslmode="require"  # Always use SSL with Vercel
        )
        
        return connection
    
    def test_connection(self) -> bool:
        """Test database connection"""
        try:
            conn = self.get_connection()
            cur = conn.cursor()
            cur.execute("SELECT 1")
            result = cur.fetchone()
            conn.close()
            return result == (1,)
        except Exception as e:
            print(f"Database connection test failed: {e}")
            return False
```

### **Vercel-Optimized FastAPI Setup**

```python
# api/index.py (Vercel entry point)
from fastapi import FastAPI, Depends
from src.database_vercel import VercelDatabase
from src.auth_simple import auth_manager

app = FastAPI(
    title="Research Intelligence Platform - Vercel Edition",
    version="1.0.0"
)

# Vercel database connection
db = VercelDatabase()

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "database": db.test_connection(),
        "deployment": "vercel"
    }
```

---

## 🚀 **Deployment Process**

### **Step 1: Install Vercel CLI**
```bash
npm install -g vercel
vercel login
```

### **Step 2: Deploy**
```bash
# Add environment variables
vercel env add DATABASE_URL production
vercel env add JWT_SECRET_KEY production
vercel env add API_KEY production

# Deploy
vercel --prod
```

### **Step 3: Verify Deployment**
```bash
# Test your deployment
curl https://your-app.vercel.app/health
curl https://your-app.vercel.app/api/v1/status
```

---

## 📊 **Cost Analysis**

### **Vercel Pricing (Free Tier)**:
- **Function Invocations**: 125,000/month ✅
- **Build Minutes**: 6,000/month ✅
- **Bandwidth**: 100GB/month ✅
- **Environment Variables**: 64 ✅
- **Concurrent Builds**: 1 ✅

### **PostgreSQL Options**:
- **Vercel Postgres**: 1GB storage, 10,000 rows ✅
- **Supabase**: 500MB storage ✅
- **Railway**: 500MB storage ✅

### **Total Cost**: **$0.00/month** ✅

---

## 🔒 **Security Configuration**

### **Environment Variables Setup**:
```bash
# Security
JWT_SECRET_KEY=$(openssl rand -base64 64)
API_KEY=$(openssl rand -base64 32)

# Database
DATABASE_URL=your-postgres-connection-string

# Application
ENVIRONMENT=production
LOG_LEVEL=info
RATE_LIMIT=1000/hour
```

### **SSL/HTTPS**: **Automatic with Vercel** ✅

---

## 📈 **Monitoring & Analytics**

### **Built-in Monitoring**:
- ✅ **Vercel Analytics**: Performance metrics
- ✅ **Vercel Logs**: Real-time logging
- ✅ **Function Insights**: Cold start analysis
- ✅ **Error Tracking**: Automatic error reporting

### **Custom Monitoring**:
- ✅ **Prometheus Metrics**: Custom metrics
- ✅ **Health Checks**: Endpoint monitoring
- ✅ **Performance Tracking**: Response time analysis

---

## 🎯 **Next Steps After Deployment**

1. **✅ Set up PostgreSQL database** (follow guide above)
2. **✅ Configure custom domain** (optional)
3. **✅ Set up monitoring dashboard**
4. **✅ Configure backup strategy**
5. **✅ Set up SSL certificates** (automatic with Vercel)

---

## 🏆 **Achievement: Zero-Cost Production Deployment**

**✅ Total Cost**: $0.00/month  
**✅ Enterprise Security**: Implemented  
**✅ Global CDN**: Automatic  
**✅ SSL/HTTPS**: Automatic  
**✅ Monitoring**: Built-in  

**🎉 Your institutional research platform is now live on Vercel with enterprise-grade security at zero cost!** 🚀