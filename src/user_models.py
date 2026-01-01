#!/usr/bin/env python3
"""
User Models and Database Schema
Enterprise user management for institutional research platform
"""

from datetime import datetime, timedelta
from typing import Optional, List
from sqlalchemy import Column, String, Integer, DateTime, Boolean, Text, ForeignKey, Table
from sqlalchemy.orm import relationship, declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

# Association table for user roles
user_roles = Table(
    'user_roles', Base.metadata,
    Column('user_id', String(255), ForeignKey('users.user_id'), primary_key=True),
    Column('role_id', String(50), ForeignKey('roles.role_id'), primary_key=True),
    Column('created_at', DateTime, default=func.now()),
    Column('created_by', String(255), ForeignKey('users.user_id'))
)

class Role(Base):
    """User roles for RBAC"""
    __tablename__ = "roles"
    
    role_id = Column(String(50), primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    description = Column(Text)
    permissions = Column(Text)  # JSON array of permissions
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    users = relationship("User", secondary=user_roles, back_populates="roles")

class User(Base):
    """Enterprise user model"""
    __tablename__ = "users"
    
    # Primary fields
    user_id = Column(String(255), primary_key=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    
    # Profile information
    first_name = Column(String(100))
    last_name = Column(String(100))
    phone = Column(String(50))
    company = Column(String(200))
    job_title = Column(String(200))
    department = Column(String(200))
    
    # Status and settings
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    is_locked = Column(Boolean, default=False)
    
    # Security fields
    failed_login_attempts = Column(Integer, default=0)
    last_failed_login = Column(DateTime)
    password_changed_at = Column(DateTime)
    
    # Audit fields
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    last_login = Column(DateTime)
    created_by = Column(String(255), ForeignKey('users.user_id'))
    
    # Relationships
    roles = relationship("Role", secondary=user_roles, back_populates="users")
    sessions = relationship("UserSession", back_populates="user", cascade="all, delete-orphan")
    audit_logs = relationship("UserAuditLog", back_populates="user", cascade="all, delete-orphan")
    api_keys = relationship("APIKey", back_populates="user", cascade="all, delete-orphan")
    
    @property
    def full_name(self) -> str:
        """Get user's full name"""
        if self.first_name and self.last_name:
            return f"{self.first_name} {self.last_name}"
        return self.email
    
    @property
    def is_admin(self) -> bool:
        """Check if user has admin role"""
        return any(role.role_id == "admin" for role in self.roles)
    
    @property
    def permissions(self) -> List[str]:
        """Get all permissions from user's roles"""
        perms = set()
        for role in self.roles:
            if role.is_active and role.permissions:
                import json
                try:
                    role_perms = json.loads(role.permissions)
                    perms.update(role_perms)
                except json.JSONDecodeError:
                    pass
        return list(perms)
    
    def has_permission(self, permission: str) -> bool:
        """Check if user has specific permission"""
        return permission in self.permissions or "all" in self.permissions
    
    def can_access_document(self, document_id: str) -> bool:
        """Check if user can access specific document"""
        # Basic implementation - can be enhanced with document-level permissions
        if self.is_admin:
            return True
        
        # For now, analysts and viewers can access all documents
        return self.has_permission("read_documents")
    
    def increment_failed_login(self):
        """Increment failed login attempts"""
        self.failed_login_attempts += 1
        self.last_failed_login = func.now()
    
    def reset_failed_login(self):
        """Reset failed login attempts"""
        self.failed_login_attempts = 0
        self.last_failed_login = None
    
    def is_locked_out(self, max_attempts: int = 5, lockout_duration: timedelta = None) -> bool:
        """Check if user account is locked out"""
        if lockout_duration is None:
            lockout_duration = timedelta(minutes=15)
        
        if self.failed_login_attempts >= max_attempts and self.last_failed_login:
            time_since_last_fail = datetime.utcnow() - self.last_failed_login
            return time_since_last_fail < lockout_duration
        
        return False

class UserSession(Base):
    """User session management"""
    __tablename__ = "user_sessions"
    
    session_id = Column(String(255), primary_key=True)
    user_id = Column(String(255), ForeignKey('users.user_id'), nullable=False)
    ip_address = Column(String(45))  # IPv6 compatible
    user_agent = Column(String(500))
    
    # Token information
    access_token = Column(Text)
    refresh_token = Column(Text)
    
    # Session timing
    created_at = Column(DateTime, default=func.now())
    expires_at = Column(DateTime, nullable=False)
    last_activity = Column(DateTime, default=func.now())
    
    # Status
    is_active = Column(Boolean, default=True)
    is_revoked = Column(Boolean, default=False)
    
    # Relationships
    user = relationship("User", back_populates="sessions")
    
    def is_expired(self) -> bool:
        """Check if session is expired"""
        return datetime.utcnow() > self.expires_at
    
    def update_activity(self):
        """Update last activity timestamp"""
        self.last_activity = func.now()

class UserAuditLog(Base):
    """User activity audit logging"""
    __tablename__ = "user_audit_logs"
    
    log_id = Column(String(255), primary_key=True)
    user_id = Column(String(255), ForeignKey('users.user_id'), nullable=False)
    action = Column(String(100), nullable=False)  # login, logout, document_access, etc.
    
    # Details
    resource_type = Column(String(50))  # document, user, api_key, etc.
    resource_id = Column(String(255))
    details = Column(Text)  # JSON details
    
    # Context
    ip_address = Column(String(45))
    user_agent = Column(String(500))
    
    # Timing
    created_at = Column(DateTime, default=func.now())
    
    # Status
    success = Column(Boolean, default=True)
    error_message = Column(Text)
    
    # Relationships
    user = relationship("User", back_populates="audit_logs")
    
    @classmethod
    def create_log(cls, user_id: str, action: str, resource_type: str = None, 
                   resource_id: str = None, details: Optional[dict] = None, success: bool = True,
                   error_message: str = None, ip_address: str = None, user_agent: str = None):
        """Create audit log entry"""
        import json
        import secrets
        
        log = cls(
            log_id=secrets.token_urlsafe(16),
            user_id=user_id,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            details=json.dumps(details) if details else None,
            success=success,
            error_message=error_message,
            ip_address=ip_address,
            user_agent=user_agent
        )
        return log

class APIKey(Base):
    """API key management for service-to-service authentication"""
    __tablename__ = "api_keys"
    
    key_id = Column(String(255), primary_key=True)
    user_id = Column(String(255), ForeignKey('users.user_id'), nullable=False)
    
    # Key information
    name = Column(String(100), nullable=False)
    key_hash = Column(String(255), nullable=False)  # Hashed key for security
    prefix = Column(String(20), nullable=False)  # First few characters for identification
    
    # Permissions
    permissions = Column(Text)  # JSON array of specific permissions
    
    # Usage limits
    daily_limit = Column(Integer, default=1000)
    monthly_limit = Column(Integer, default=30000)
    
    # Usage tracking
    usage_today = Column(Integer, default=0)
    usage_this_month = Column(Integer, default=0)
    last_used_at = Column(DateTime)
    
    # Status
    is_active = Column(Boolean, default=True)
    expires_at = Column(DateTime, nullable=False)
    
    # Audit
    created_at = Column(DateTime, default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="api_keys")
    
    def is_expired(self) -> bool:
        """Check if API key is expired"""
        return datetime.utcnow() > self.expires_at
    
    def can_use(self, amount: int = 1) -> bool:
        """Check if API key can be used (within limits and active)"""
        if not self.is_active or self.is_expired():
            return False
        
        # Check daily limit
        if self.usage_today + amount > self.daily_limit:
            return False
        
        # Check monthly limit
        if self.usage_this_month + amount > self.monthly_limit:
            return False
        
        return True
    
    def record_usage(self, amount: int = 1):
        """Record API key usage"""
        self.usage_today += amount
        self.usage_this_month += amount
        self.last_used_at = func.now()
    
    def reset_daily_usage(self):
        """Reset daily usage counter"""
        self.usage_today = 0

# Security and compliance models
class SecurityIncident(Base):
    """Security incident tracking"""
    __tablename__ = "security_incidents"
    
    incident_id = Column(String(255), primary_key=True)
    user_id = Column(String(255), ForeignKey('users.user_id'))
    
    incident_type = Column(String(50), nullable=False)  # failed_login, suspicious_activity, etc.
    severity = Column(String(20), nullable=False)  # low, medium, high, critical
    
    description = Column(Text)
    ip_address = Column(String(45))
    user_agent = Column(String(500))
    
    # Status tracking
    status = Column(String(50), default="open")  # open, investigating, resolved
    resolution = Column(Text)
    
    # Timing
    created_at = Column(DateTime, default=func.now())
    resolved_at = Column(DateTime)
    
    # Relationships
    user = relationship("User")

class CompliancePolicy(Base):
    """Compliance and security policies"""
    __tablename__ = "compliance_policies"
    
    policy_id = Column(String(255), primary_key=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)
    
    policy_type = Column(String(50), nullable=False)  # password, session, data_retention, etc.
    
    # Policy content
    content = Column(Text, nullable=False)  # JSON policy configuration
    
    # Status
    is_active = Column(Boolean, default=True)
    version = Column(Integer, default=1)
    
    # Timing
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    def get_policy_content(self) -> Optional[dict]:
        """Get policy content as dictionary"""
        import json
        try:
            return json.loads(self.content)
        except json.JSONDecodeError:
            return {}

# Helper functions for user management
def create_default_roles() -> List[Role]:
    """Create default system roles"""
    default_roles = [
        Role(
            role_id="admin",
            name="Administrator",
            description="Full system access and management",
            permissions='["all"]'
        ),
        Role(
            role_id="analyst",
            name="Financial Analyst",
            description="Can upload and analyze documents",
            permissions='["read_documents", "upload_documents", "read_analysis", "export_data"]'
        ),
        Role(
            role_id="viewer",
            name="Viewer",
            description="Read-only access to documents and analysis",
            permissions='["read_documents", "read_analysis"]'
        ),
        Role(
            role_id="api_user",
            name="API User",
            description="Service account for API access",
            permissions='["api_access", "read_documents", "upload_documents"]'
        )
    ]
    return default_roles

def create_default_admin_user() -> User:
    """Create default admin user"""
    from src.auth import auth_manager
    
    admin_user = User(
        user_id="admin_001",
        email="admin@institution.com",
        username="admin",
        hashed_password=auth_manager.hash_password("ChangeMe123!"),  # Change in production!
        first_name="System",
        last_name="Administrator",
        role="admin",
        is_verified=True
    )
    return admin_user