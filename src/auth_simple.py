#!/usr/bin/env python3
"""
Simple Authentication System
Alternative authentication without passlib to avoid bcrypt version issues
"""

from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List
from jose import JWTError, jwt
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer
import secrets
import hashlib
import os

# Security configuration
SECRET_KEY = os.getenv("JWT_SECRET_KEY", secrets.token_urlsafe(32))
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7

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

# Simple user model
class User:
    def __init__(self, user_id: str, email: str, password_hash: str, role: str = "viewer"):
        self.user_id = user_id
        self.email = email
        self.password_hash = password_hash
        self.role = role
        self.is_active = True
        self.is_verified = False
        self.created_at = datetime.utcnow()
        self.last_login = None
        self.first_name = ""
        self.last_name = ""
        self.company = ""
        self.job_title = ""
    
    @property
    def full_name(self) -> str:
        if self.first_name and self.last_name:
            return f"{self.first_name} {self.last_name}"
        return self.email
    
    @property
    def is_admin(self) -> bool:
        return self.role == "admin"
    
    @property
    def permissions(self) -> List[str]:
        """Get all permissions from user's role"""
        role_config = AuthConfig.ROLES.get(self.role)
        if role_config:
            return role_config["permissions"]
        return []
    
    def has_permission(self, permission: str) -> bool:
        """Check if user has specific permission"""
        permissions = self.permissions
        return permission in permissions or "all" in permissions

class TokenData:
    def __init__(self, user_id: Optional[str] = None, role: Optional[str] = None):
        self.user_id = user_id
        self.role = role

class SimpleAuthManager:
    """Simple authentication manager without passlib"""
    
    def __init__(self):
        self.users = {}  # In production, this would be a database
        self.blacklisted_tokens = set()  # Token blacklist for logout
        self.failed_login_attempts = {}  # Track failed attempts
        self.max_failed_attempts = 5
        self.lockout_duration = timedelta(minutes=15)
    
    def hash_password(self, password: str) -> str:
        """Hash a password using SHA-256 with salt"""
        # Simple but effective password hashing
        salt = "institutional_research_salt_2025"  # In production, use proper salt
        salted_password = password + salt
        return hashlib.sha256(salted_password.encode()).hexdigest()
    
    def verify_password(self, plain_password: str, password_hash: str) -> bool:
        """Verify a password against its hash"""
        try:
            # Check password length (bcrypt compatibility)
            if len(plain_password.encode('utf-8')) > 72:
                plain_password = plain_password[:72]
            
            computed_hash = self.hash_password(plain_password)
            return computed_hash == password_hash
        except Exception:
            return False
    
    def create_access_token(self, data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
        """Create JWT access token"""
        to_encode = data.copy()
        
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=AuthConfig.ACCESS_TOKEN_EXPIRE_MINUTES)
        
        to_encode.update({
            "exp": expire,
            "iat": datetime.utcnow(),
            "type": "access"
        })
        
        encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        return encoded_jwt
    
    def create_refresh_token(self, user_id: str) -> str:
        """Create JWT refresh token"""
        expire = datetime.utcnow() + timedelta(days=AuthConfig.REFRESH_TOKEN_EXPIRE_DAYS)
        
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
        password_hash = self.hash_password(password)
        
        user = User(
            user_id=user_id,
            email=email,
            password_hash=password_hash,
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
        
        if not self.verify_password(password, user.password_hash):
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

# Global auth manager instance
auth_manager = SimpleAuthManager()

# Security dependency functions
def get_current_user(credentials = Depends(HTTPBearer())):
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
    mock_user = User(
        user_id=token_data.user_id,
        email="enterprise@institution.com",
        password_hash="",
        role=token_data.role or "analyst"
    )
    
    return mock_user

def get_current_active_user(current_user = Depends(get_current_user)):
    """Get current active user"""
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user

def require_role(allowed_roles: List[str]):
    """Dependency to require specific role(s)"""
    def role_checker(current_user = Depends(get_current_user)):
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

# Security utility functions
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