#!/usr/bin/env python3
"""
Authentication and Authorization System
Enterprise-grade security for institutional research platform
"""

from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
import os
import secrets

# Security configuration
SECRET_KEY = os.getenv("JWT_SECRET_KEY", secrets.token_urlsafe(32))
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7

# Password hashing - handle bcrypt version compatibility
try:
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
except Exception as e:
    # Fallback for bcrypt version issues
    print(f"⚠️ bcrypt version issue: {e}")
    print("Using fallback bcrypt implementation...")
    import bcrypt
    
    class FallbackCryptContext:
        def hash(self, password: str) -> str:
            # Ensure password is not too long for bcrypt
            if len(password.encode('utf-8')) > 72:
                password = password[:72]
            return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        
        def verify(self, password: str, hashed: str) -> bool:
            # Ensure password is not too long for bcrypt
            if len(password.encode('utf-8')) > 72:
                password = password[:72]
            return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    
    pwd_context = FallbackCryptContext()
security = HTTPBearer()

class AuthConfig:
    """Authentication configuration"""
    SECRET_KEY = SECRET_KEY
    ALGORITHM = ALGORITHM
    ACCESS_TOKEN_EXPIRE_MINUTES = ACCESS_TOKEN_EXPIRE_MINUTES
    REFRESH_TOKEN_EXPIRE_DAYS = REFRESH_TOKEN_EXPIRE_DAYS
    
    # Role definitions
    ROLES = {
        "admin": {
            "name": "Administrator",
            "permissions": ["all"]
        },
        "analyst": {
            "name": "Financial Analyst", 
            "permissions": [
                "read_documents",
                "upload_documents", 
                "read_analysis",
                "export_data"
            ]
        },
        "viewer": {
            "name": "Viewer",
            "permissions": [
                "read_documents",
                "read_analysis"
            ]
        }
    }

# User model (simplified - would normally be in database)
class User:
    def __init__(self, user_id: str, email: str, hashed_password: str, role: str = "viewer"):
        self.user_id = user_id
        self.email = email
        self.hashed_password = hashed_password
        self.role = role
        self.is_active = True
        self.created_at = datetime.utcnow()
        self.last_login = None

class TokenData:
    def __init__(self, user_id: Optional[str] = None, role: Optional[str] = None):
        self.user_id = user_id
        self.role = role

class AuthManager:
    """Enterprise-grade authentication manager"""
    
    def __init__(self):
        self.users = {}  # In production, this would be a database
        self.blacklisted_tokens = set()  # Token blacklist for logout
        self.failed_login_attempts = {}  # Track failed attempts
        self.max_failed_attempts = 5
        self.lockout_duration = timedelta(minutes=15)
    
    def hash_password(self, password: str) -> str:
        """Hash a password using bcrypt"""
        return pwd_context.hash(password)
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verify a password against its hash"""
        return pwd_context.verify(plain_password, hashed_password)
    
    def create_access_token(self, data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
        """Create JWT access token"""
        to_encode = data.copy()
        
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        
        to_encode.update({
            "exp": expire,
            "iat": datetime.utcnow(),
            "type": "access"
        })
        
        encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        return encoded_jwt
    
    def create_refresh_token(self, user_id: str) -> str:
        """Create JWT refresh token"""
        expire = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
        
        to_encode = {
            "user_id": user_id,
            "exp": expire,
            "iat": datetime.utcnow(),
            "type": "refresh"
        }
        
        encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        return encoded_jwt
    
    def verify_token(self, token: str) -> Optional[TokenData]:
        """Verify and decode JWT token"""
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            
            # Check if token is blacklisted
            if token in self.blacklisted_tokens:
                return None
            
            user_id: str = payload.get("sub")
            role: str = payload.get("role")
            
            if user_id is None:
                return None
                
            return TokenData(user_id=user_id, role=role)
            
        except JWTError:
            return None
    
    def create_user(self, email: str, password: str, role: str = "viewer") -> User:
        """Create a new user"""
        if email in self.users:
            raise ValueError("User already exists")
        
        user_id = secrets.token_urlsafe(16)
        hashed_password = self.hash_password(password)
        
        user = User(
            user_id=user_id,
            email=email,
            hashed_password=hashed_password,
            role=role
        )
        
        self.users[email] = user
        return user
    
    def authenticate_user(self, email: str, password: str) -> Optional[User]:
        """Authenticate user with email and password"""
        user = self.users.get(email)
        
        if not user:
            return None
        
        if not user.is_active:
            return None
        
        if not self.verify_password(password, user.hashed_password):
            # Track failed login attempts
            self._record_failed_attempt(email)
            return None
        
        # Reset failed attempts on successful login
        self._reset_failed_attempts(email)
        user.last_login = datetime.utcnow()
        return user
    
    def get_user_permissions(self, role: str) -> List[str]:
        """Get permissions for a specific role"""
        role_config = AuthConfig.ROLES.get(role)
        return role_config["permissions"] if role_config else []
    
    def has_permission(self, user_role: str, permission: str) -> bool:
        """Check if user role has specific permission"""
        permissions = self.get_user_permissions(user_role)
        return permission in permissions or "all" in permissions
    
    def blacklist_token(self, token: str):
        """Add token to blacklist (for logout)"""
        self.blacklisted_tokens.add(token)
    
    def _record_failed_attempt(self, email: str):
        """Record a failed login attempt"""
        now = datetime.utcnow()
        if email not in self.failed_login_attempts:
            self.failed_login_attempts[email] = []
        
        self.failed_login_attempts[email].append(now)
        
        # Clean up old attempts (older than lockout duration)
        cutoff = now - self.lockout_duration
        self.failed_login_attempts[email] = [
            attempt for attempt in self.failed_login_attempts[email] 
            if attempt > cutoff
        ]
        
        # Check if account should be locked
        if len(self.failed_login_attempts[email]) >= self.max_failed_attempts:
            # In production, would lock account here
            print(f"Account {email} would be locked due to too many failed attempts")
    
    def _reset_failed_attempts(self, email: str):
        """Reset failed login attempts for user"""
        if email in self.failed_login_attempts:
            del self.failed_login_attempts[email]

# Global auth manager instance
auth_manager = AuthManager()

# Security dependency functions
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> User:
    """Get current authenticated user"""
    token_data = auth_manager.verify_token(credentials.credentials)
    
    if token_data is None or token_data.user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # In production, would fetch from database
    # For now, return a mock user
    from src.database_manager import get_db
    db = next(get_db())
    
    # Mock user for development - replace with real database lookup
    mock_user = User(
        user_id=token_data.user_id,
        email="enterprise@institution.com",
        hashed_password="",
        role=token_data.role or "analyst"
    )
    
    return mock_user

def get_current_active_user(current_user: User = Depends(get_current_user)) -> User:
    """Get current active user"""
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user

def require_role(allowed_roles: List[str]):
    """Dependency to require specific role(s)"""
    def role_checker(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Operation requires one of these roles: {allowed_roles}"
            )
        return current_user
    return role_checker

# Common role requirements
require_admin = require_role(["admin"])
require_analyst = require_role(["analyst", "admin"])
require_viewer = require_role(["viewer", "analyst", "admin"])

class SecurityValidator:
    """Input validation and sanitization"""
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_password(password: str) -> bool:
        """Validate password strength"""
        if len(password) < 8:
            return False
        if not any(c.isupper() for c in password):
            return False
        if not any(c.islower() for c in password):
            return False
        if not any(c.isdigit() for c in password):
            return False
        if not any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
            return False
        return True
    
    @staticmethod
    def sanitize_input(input_string: str) -> str:
        """Sanitize user input to prevent XSS"""
        import html
        # Remove any HTML tags
        import re
        clean = re.sub(r'<[^>]+>', '', input_string)
        # Escape remaining special characters
        clean = html.escape(clean)
        return clean

# Security middleware functions
def validate_api_key(api_key: str) -> bool:
    """Validate API key (for service-to-service authentication)"""
    # In production, would validate against database
    expected_key = os.getenv("API_KEY", "test-key-change-in-production")
    return api_key == expected_key

def generate_secure_token(length: int = 32) -> str:
    """Generate cryptographically secure random token"""
    return secrets.token_urlsafe(length)

def hash_sensitive_data(data: str) -> str:
    """Hash sensitive data for storage"""
    import hashlib
    return hashlib.sha256(data.encode()).hexdigest()

# Security headers configuration
SECURITY_HEADERS = {
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "X-XSS-Protection": "1; mode=block",
    "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
    "Content-Security-Policy": "default-src 'self'",
    "Referrer-Policy": "strict-origin-when-cross-origin",
    "Permissions-Policy": "geolocation=(), microphone=(), camera=()"
}