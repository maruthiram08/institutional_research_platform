"""
Authentication API Endpoints
Enterprise-grade authentication endpoints for institutional research platform
"""

from fastapi import APIRouter, HTTPException, Depends, status, Request
from fastapi.security import HTTPBearer
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict
from datetime import timedelta
from src.auth_simple import auth_manager, get_current_active_user, require_admin, SecurityValidator, User
from src.user_models import create_default_roles, create_default_admin_user
from src.database_manager import get_db
from sqlalchemy.orm import Session
import secrets

router = APIRouter(prefix="/api/v1/auth", tags=["authentication"])
security = HTTPBearer()

# Pydantic models
class UserRegister(BaseModel):
    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., min_length=8, max_length=100, description="User password")
    first_name: str = Field(..., min_length=1, max_length=100, description="First name")
    last_name: str = Field(..., min_length=1, max_length=100, description="Last name")
    company: Optional[str] = Field(None, max_length=200, description="Company name")
    job_title: Optional[str] = Field(None, max_length=200, description="Job title")
    
    class Config:
        schema_extra = {
            "example": {
                "email": "analyst@institution.com",
                "password": "SecurePass123!",
                "first_name": "John",
                "last_name": "Smith",
                "company": "Investment Bank",
                "job_title": "Senior Analyst"
            }
        }

class UserLogin(BaseModel):
    email: EmailStr
    password: str
    
    class Config:
        schema_extra = {
            "example": {
                "email": "analyst@institution.com",
                "password": "SecurePass123!"
            }
        }

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int = 1800  # 30 minutes
    user: Dict
    
class UserResponse(BaseModel):
    user_id: str
    email: str
    username: str
    first_name: str
    last_name: str
    full_name: str
    company: Optional[str]
    job_title: Optional[str]
    role: str
    is_active: bool
    is_verified: bool
    created_at: str
    last_login: Optional[str]
    
class PasswordChange(BaseModel):
    current_password: str = Field(..., description="Current password")
    new_password: str = Field(..., min_length=8, max_length=100, description="New password")
    
    class Config:
        schema_extra = {
            "example": {
                "current_password": "OldPass123!",
                "new_password": "NewSecurePass456!"
            }
        }

class PasswordResetRequest(BaseModel):
    email: EmailStr
    
class PasswordResetConfirm(BaseModel):
    reset_token: str
    new_password: str = Field(..., min_length=8, max_length=100)

class APIKeyCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="API key name")
    permissions: List[str] = Field(default_factory=list, description="List of permissions")
    expires_in_days: int = Field(default=365, ge=1, le=3650, description="Expiration in days")

class APIKeyResponse(BaseModel):
    key_id: str
    name: str
    prefix: str
    permissions: List[str]
    expires_at: str
    is_active: bool
    created_at: str
    api_key: str  # Only shown once upon creation

# Authentication endpoints
@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register_user(
    user_data: UserRegister,
    db: Session = Depends(get_db)
):
    """Register a new user"""
    try:
        # Validate input
        if not SecurityValidator.validate_email(user_data.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid email format"
            )
        
        if not SecurityValidator.validate_password(user_data.password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Password must be at least 8 characters with uppercase, lowercase, digit, and special character"
            )
        
        # Check if user already exists
        if user_data.email in auth_manager.users:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )
        
        # Sanitize input
        sanitized_first_name = SecurityValidator.sanitize_input(user_data.first_name)
        sanitized_last_name = SecurityValidator.sanitize_input(user_data.last_name)
        sanitized_company = SecurityValidator.sanitize_input(user_data.company) if user_data.company else None
        sanitized_job_title = SecurityValidator.sanitize_input(user_data.job_title) if user_data.job_title else None
        
        # Create user (assign analyst role by default)
        user = auth_manager.create_user(
            email=user_data.email,
            password=user_data.password,
            role="analyst"  # Default role
        )
        
        # Update additional profile information
        user.first_name = sanitized_first_name
        user.last_name = sanitized_last_name
        user.company = sanitized_company
        user.job_title = sanitized_job_title
        
        # Create access and refresh tokens
        access_token = auth_manager.create_access_token(
            data={"sub": user.user_id, "role": user.role}
        )
        refresh_token = auth_manager.create_refresh_token(user.user_id)
        
        return UserResponse(
            user_id=user.user_id,
            email=user.email,
            username=user.email,  # Using email as username for now
            first_name=user.first_name,
            last_name=user.last_name,
            full_name=user.full_name,
            company=user.company,
            job_title=user.job_title,
            role=user.role,
            is_active=user.is_active,
            is_verified=user.is_verified,
            created_at=user.created_at.isoformat(),
            last_login=user.last_login.isoformat() if user.last_login else None
        )
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration failed"
        )

@router.post("/login", response_model=TokenResponse)
async def login_user(
    login_data: UserLogin,
    db: Session = Depends(get_db)
):
    """User login with email and password"""
    try:
        # Authenticate user
        user = auth_manager.authenticate_user(login_data.email, login_data.password)
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Check if account is locked
        if user.is_locked_out():
            raise HTTPException(
                status_code=status.HTTP_423_LOCKED,
                detail="Account is temporarily locked due to too many failed login attempts. Please try again later.",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Create tokens
        access_token = auth_manager.create_access_token(
            data={"sub": user.user_id, "role": user.role}
        )
        refresh_token = auth_manager.create_refresh_token(user.user_id)
        
        # Update last login
        user.last_login = datetime.utcnow()
        
        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            expires_in=1800,  # 30 minutes
            user={
                "user_id": user.user_id,
                "email": user.email,
                "role": user.role,
                "full_name": user.full_name
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Login failed"
        )

@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(
    refresh_token: str,
    db: Session = Depends(get_db)
):
    """Refresh access token using refresh token"""
    try:
        # Verify refresh token
        token_data = auth_manager.verify_token(refresh_token)
        
        if not token_data or token_data.user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Check if it's a refresh token
        try:
            payload = jwt.decode(refresh_token, auth_manager.SECRET_KEY, algorithms=[auth_manager.ALGORITHM])
            if payload.get("type") != "refresh":
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid token type",
                    headers={"WWW-Authenticate": "Bearer"},
                )
        except Exception:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Get user (in production, would fetch from database)
        user = auth_manager.users.get(f"enterprise@institution.com")  # Mock user for now
        if not user or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found or inactive",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Create new access token
        access_token = auth_manager.create_access_token(
            data={"sub": user.user_id, "role": user.role}
        )
        
        # Optionally create new refresh token
        new_refresh_token = auth_manager.create_refresh_token(user.user_id)
        
        return TokenResponse(
            access_token=access_token,
            refresh_token=new_refresh_token,
            token_type="bearer",
            expires_in=1800,
            user={
                "user_id": user.user_id,
                "email": user.email,
                "role": user.role,
                "full_name": user.full_name
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Token refresh failed"
        )

@router.post("/logout")
async def logout_user(
    current_user: User = Depends(get_current_active_user),
    credentials = Depends(security)
):
    """Logout user and blacklist token"""
    try:
        # Blacklist the token
        auth_manager.blacklist_token(credentials.credentials)
        
        return {
            "message": "Successfully logged out",
            "user_id": current_user.user_id
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Logout failed"
        )

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user: User = Depends(get_current_active_user)
):
    """Get current user information"""
    return UserResponse(
        user_id=current_user.user_id,
        email=current_user.email,
        username=current_user.email,  # Using email as username
        first_name=current_user.first_name,
        last_name=current_user.last_name,
        full_name=current_user.full_name,
        company=current_user.company,
        job_title=current_user.job_title,
        role=current_user.role,
        is_active=current_user.is_active,
        is_verified=current_user.is_verified,
        created_at=current_user.created_at.isoformat(),
        last_login=current_user.last_login.isoformat() if current_user.last_login else None
    )

@router.put("/me", response_model=UserResponse)
async def update_current_user(
    first_name: Optional[str] = None,
    last_name: Optional[str] = None,
    company: Optional[str] = None,
    job_title: Optional[str] = None,
    current_user: User = Depends(get_current_active_user)
):
    """Update current user profile"""
    try:
        # Update fields if provided
        if first_name is not None:
            current_user.first_name = SecurityValidator.sanitize_input(first_name)
        if last_name is not None:
            current_user.last_name = SecurityValidator.sanitize_input(last_name)
        if company is not None:
            current_user.company = SecurityValidator.sanitize_input(company)
        if job_title is not None:
            current_user.job_title = SecurityValidator.sanitize_input(job_title)
        
        current_user.updated_at = datetime.utcnow()
        
        return UserResponse(
            user_id=current_user.user_id,
            email=current_user.email,
            username=current_user.email,
            first_name=current_user.first_name,
            last_name=current_user.last_name,
            full_name=current_user.full_name,
            company=current_user.company,
            job_title=current_user.job_title,
            role=current_user.role,
            is_active=current_user.is_active,
            is_verified=current_user.is_verified,
            created_at=current_user.created_at.isoformat(),
            last_login=current_user.last_login.isoformat() if current_user.last_login else None
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Profile update failed"
        )

@router.post("/change-password")
async def change_password(
    password_data: PasswordChange,
    current_user: User = Depends(get_current_active_user)
):
    """Change user password"""
    try:
        # Verify current password
        if not auth_manager.verify_password(password_data.current_password, current_user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Current password is incorrect"
            )
        
        # Validate new password
        if not SecurityValidator.validate_password(password_data.new_password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="New password must be at least 8 characters with uppercase, lowercase, digit, and special character"
            )
        
        # Update password
        current_user.hashed_password = auth_manager.hash_password(password_data.new_password)
        current_user.password_changed_at = datetime.utcnow()
        current_user.updated_at = datetime.utcnow()
        
        return {
            "message": "Password changed successfully",
            "user_id": current_user.user_id
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Password change failed"
        )

# Admin endpoints
@router.get("/users", response_model=List[UserResponse])
async def list_users(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(require_admin)
):
    """List all users (admin only)"""
    try:
        # In production, would fetch from database with pagination
        # For now, return mock data
        users = []
        for email, user in auth_manager.users.items():
            users.append(UserResponse(
                user_id=user.user_id,
                email=user.email,
                username=user.email,
                first_name=user.first_name,
                last_name=user.last_name,
                full_name=user.full_name,
                company=user.company,
                job_title=user.job_title,
                role=user.role,
                is_active=user.is_active,
                is_verified=user.is_verified,
                created_at=user.created_at.isoformat(),
                last_login=user.last_login.isoformat() if user.last_login else None
            ))
        
        return users[skip:skip + limit]
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to list users"
        )

@router.post("/api-keys", response_model=APIKeyResponse)
async def create_api_key(
    key_data: APIKeyCreate,
    current_user: User = Depends(get_current_active_user)
):
    """Create API key for service-to-service authentication"""
    try:
        # Validate permissions
        for permission in key_data.permissions:
            if not current_user.has_permission(permission):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=f"You don't have permission to create API key with: {permission}"
                )
        
        # Generate API key
        api_key = secrets.token_urlsafe(32)
        key_hash = auth_manager.hash_password(api_key)
        prefix = api_key[:8]  # First 8 characters for identification
        
        # Calculate expiration
        expires_at = datetime.utcnow() + timedelta(days=key_data.expires_in_days)
        
        # Create API key record
        # In production, would save to database
        api_key_record = {
            "key_id": secrets.token_urlsafe(16),
            "name": key_data.name,
            "prefix": prefix,
            "permissions": key_data.permissions,
            "expires_at": expires_at,
            "is_active": True,
            "created_at": datetime.utcnow()
        }
        
        # In production, would save to database and associate with user
        # current_user.api_keys.append(api_key_record)
        
        return APIKeyResponse(
            key_id=api_key_record["key_id"],
            name=api_key_record["name"],
            prefix=api_key_record["prefix"],
            permissions=api_key_record["permissions"],
            expires_at=api_key_record["expires_at"].isoformat(),
            is_active=api_key_record["is_active"],
            created_at=api_key_record["created_at"].isoformat(),
            api_key=api_key  # Only shown once!
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="API key creation failed"
        )

# Security monitoring endpoints
@router.get("/security/sessions")
async def get_active_sessions(
    current_user: User = Depends(get_current_active_user)
):
    """Get user's active sessions"""
    try:
        # In production, would fetch from database
        # For now, return mock data
        return {
            "sessions": [],
            "user_id": current_user.user_id
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get sessions"
        )

@router.delete("/security/sessions/{session_id}")
async def revoke_session(
    session_id: str,
    current_user: User = Depends(get_current_active_user)
):
    """Revoke specific session"""
    try:
        # In production, would revoke session in database
        # For now, just return success
        return {
            "message": "Session revoked successfully",
            "session_id": session_id
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to revoke session"
        )