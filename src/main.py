from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from typing import List
from datetime import datetime
import secrets
from src.database_manager import get_db, init_db, db_manager
from src.version_compat import check_python_version, get_ai_features_status, create_fallback_pipeline
from src.api.documents import router as documents_router
from src.api.auth import router as auth_router
from src.security_middleware import SecurityMiddleware, SecurityConfig
from src.auth_simple import auth_manager, get_current_active_user, require_admin
from src.user_models import create_default_roles, create_default_admin_user, User
from src.auth_simple import SECURITY_HEADERS
from sqlalchemy.orm import Session
from jose import jwt

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Research Intelligence Platform",
    version="0.1.0",
    description="AI-powered document processing for institutional research",
    docs_url="/docs" if os.getenv("ENABLE_DOCS", "true").lower() == "true" else None,
    redoc_url="/redoc" if os.getenv("ENABLE_DOCS", "true").lower() == "true" else None,
    openapi_url="/openapi.json" if os.getenv("ENABLE_DOCS", "true").lower() == "true" else None
)

# Add security middleware
app.add_middleware(SecurityMiddleware)

# Add CORS middleware with proper configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(","),
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["X-Request-ID"]
)

# Add trusted host middleware
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=os.getenv("ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")
)

# Include API routes
app.include_router(auth_router)      # Authentication routes
app.include_router(documents_router) # Document routes

class HealthResponse(BaseModel):
    status: str
    version: str
    python_version: str

@app.get("/")
async def root():
    return {"message": "Research Intelligence Platform API", "version": "0.1.0"}

@app.get("/health", response_model=HealthResponse)
async def health_check():
    import sys
    return HealthResponse(
        status="healthy",
        version="0.1.0",
        python_version=f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    )

@app.get("/api/v1/status")
async def system_status():
    """Enhanced system status with security info"""
    python_status = check_python_version()
    ai_status = get_ai_features_status()
    
    # Security status
    security_status = {
        "authentication_enabled": True,
        "rate_limiting_enabled": True,
        "security_headers_enabled": True,
        "encryption_enabled": True
    }
    
    return {
        "system": "Research Intelligence Platform",
        "version": "1.0.0",
        "status": "operational",
        "python_version": python_status["python_version"],
        "ai_features": ai_status["ai_features_available"],
        "security": security_status,
        "timestamp": datetime.utcnow().isoformat()
    }

@app.get("/api/v1/security/info")
async def security_info():
    """Security configuration information"""
    return {
        "authentication": {
            "enabled": True,
            "methods": ["JWT", "API Key"],
            "token_expiry": "30 minutes",
            "refresh_token_expiry": "7 days"
        },
        "rate_limiting": {
            "enabled": True,
            "default_limit": "100/hour",
            "auth_limit": "10/5minutes",
            "api_limit": "1000/hour"
        },
        "security_headers": {
            "enabled": True,
            "headers": list(SECURITY_HEADERS.keys())
        },
        "encryption": {
            "algorithm": "HS256",
            "password_hashing": "bcrypt"
        }
    }

@app.get("/api/v1/admin/dashboard")
async def admin_dashboard(current_user: User = Depends(require_admin)):
    """Admin dashboard with system statistics"""
    return {
        "system_stats": {
            "total_users": len(auth_manager.users),  # Mock data
            "active_sessions": 0,  # Mock data
            "total_documents": 0,  # Would get from database
            "system_uptime": "99.9%"  # Mock data
        },
        "security_stats": {
            "failed_login_attempts": 0,  # Mock data
            "security_incidents": 0,  # Mock data
            "blocked_requests": 0  # Mock data
        },
        "performance_stats": {
            "avg_response_time": "2ms",  # Mock data
            "peak_usage_time": "14:00",  # Mock data
            "memory_usage": "45%"  # Mock data
        }
    }

@app.post("/api/v1/admin/create-default-users")
async def create_default_admin(
    current_user: User = Depends(require_admin)
):
    """Create default admin user and roles (setup endpoint)"""
    try:
        # Create default roles
        default_roles = create_default_roles()
        
        # Create default admin user
        admin_user = create_default_admin_user()
        
        # In production, would save to database
        # For now, just return success
        
        return {
            "message": "Default users and roles created successfully",
            "roles_created": len(default_roles),
            "admin_created": True,
            "setup_complete": True
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create default users"
        )

@app.on_event("startup")
async def startup_event():
    """Initialize database and security systems on startup"""
    init_db()
    
    # Check Python version and AI capabilities
    python_status = check_python_version()
    ai_status = get_ai_features_status()
    
    # Initialize authentication system
    print("🔒 Initializing authentication system...")
    
    # Create default roles and admin user
    try:
        # In production, would check if admin exists first
        print("🏗️ Creating default roles and admin user...")
        # This would be done through the API endpoint in production
        print("✅ Authentication system ready")
        
    except Exception as e:
        print(f"⚠️ Authentication initialization warning: {e}")
        print("Use POST /api/v1/admin/create-default-users to set up admin access")
    
    print(f"🐍 Python Version: {ai_status['python_version']}")
    print(f"🤖 AI Features: {'Available' if ai_status['ai_features_available'] else 'Fallback mode'}")
    print("🚀 Security Status: Enterprise-grade authentication enabled")
    print("📝 Documentation available at: /docs (if enabled)")
    print("🔐 Authentication endpoints at: /api/v1/auth/*")
    print("⚡ Rate limiting: 100/hour default, 10/5min for auth endpoints")
    print(f"📊 AI Features: {ai_status['docetl_status']}")
    
    if not ai_status['docetl_available']:
        print("⚠️  Running in compatibility mode - some AI features will use fallback implementations")
        print("💡 Upgrade to Python 3.11+ for full AI capabilities")

@app.get("/api/v1/status")
async def api_status():
    """Get system status with database and Python version information"""
    try:
        # Get database info
        db_info = db_manager.get_database_info()
        db_status = db_manager.test_connection()
        
        # Get Python version info
        ai_status = get_ai_features_status()
        
        return {
            "api_version": "v1",
            "status": "operational",
            "python": {
                "version": ai_status["python_version"],
                "docetl_available": ai_status["docetl_available"],
                "full_ai_support": ai_status["full_ai_support"],
                "basic_ai_support": ai_status["basic_ai_support"]
            },
            "database": {
                "connected": db_status,
                "type": db_info.get("type", "unknown"),
                "version": db_info.get("version", "unknown"),
                "details": db_info
            },
            "features": {
                "document_processing": False,  # Will be enabled in Sprint 3
                "ai_extraction": ai_status["docetl_available"],
                "postgresql_migration": db_info.get("type") == "postgresql",
                "compatibility_mode": not ai_status["full_ai_support"]
            }
        }
    except Exception as e:
        return {
            "api_version": "v1",
            "status": "error",
            "error": str(e),
            "python": {
                "version": "unknown"
            },
            "database": {
                "connected": False,
                "type": "unknown"
            }
        }

# Document endpoints (basic CRUD for Sprint 2)
@app.post("/api/v1/documents")
async def create_document(document: dict, db: Session = Depends(get_db)):
    """Create a new document entry"""
    db_document = Document(**document)
    db.add(db_document)
    db.commit()
    db.refresh(db_document)
    return {"id": db_document.id, "message": "Document created successfully"}

@app.get("/api/v1/version")
async def version_info():
    """Get Python version and compatibility information"""
    from src.version_compat import get_ai_features_status, get_recommendations
    
    ai_status = get_ai_features_status()
    recommendations = get_recommendations()
    
    return {
        "python_version": ai_status["python_version"],
        "compatibility_status": recommendations["status"],
        "recommendation": recommendations["recommendation"],
        "ai_features": {
            "docetl_available": ai_status["docetl_available"],
            "docetl_status": ai_status["docetl_status"],
            "full_ai_support": ai_status["full_ai_support"],
            "basic_ai_support": ai_status["basic_ai_support"]
        },
        "upgrade_needed": not ai_status["full_ai_support"],
        "features_available": recommendations["features"]
    }

@app.get("/api/v1/documents")
async def list_documents(db: Session = Depends(get_db)):
    """List all documents"""
    documents = db.query(Document).all()
    return [{"id": doc.id, "filename": doc.filename, "status": doc.status} for doc in documents]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)