#!/usr/bin/env python3
"""
Security Middleware and Utilities
Enterprise-grade security middleware for institutional research platform
"""

from fastapi import Request, Response, HTTPException, status
from fastapi.security.utils import get_authorization_scheme_param
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
import time
import json
import re
from typing import Dict, List, Optional
from datetime import datetime, timedelta
from collections import defaultdict
from src.auth import SECURITY_HEADERS, SecurityValidator

class SecurityMiddleware(BaseHTTPMiddleware):
    """Comprehensive security middleware"""
    
    def __init__(self, app):
        super().__init__(app)
        self.rate_limiter = RateLimiter()
        self.csp_nonce = secrets.token_urlsafe(16)
    
    async def dispatch(self, request: Request, call_next):
        """Process request through security middleware"""
        start_time = time.time()
        
        try:
            # Security checks
            await self._validate_request(request)
            
            # Process request
            response = await call_next(request)
            
            # Add security headers
            response = self._add_security_headers(response, request)
            
            # Log security events
            await self._log_security_event(request, response, time.time() - start_time)
            
            return response
            
        except HTTPException:
            raise
        except Exception as e:
            # Log security errors
            await self._log_security_error(request, str(e))
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Security processing error"
            )
    
    async def _validate_request(self, request: Request):
        """Validate incoming request for security threats"""
        
        # Check request size
        content_length = request.headers.get("content-length")
        if content_length:
            try:
                length = int(content_length)
                if length > 10 * 1024 * 1024:  # 10MB limit
                    raise HTTPException(
                        status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                        detail="Request too large"
                    )
            except ValueError:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Invalid content-length header"
                )
        
        # Validate content type for POST/PUT requests
        if request.method in ["POST", "PUT", "PATCH"]:
            content_type = request.headers.get("content-type", "")
            if not self._is_safe_content_type(content_type):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Unsafe content type"
                )
        
        # Validate user agent
        user_agent = request.headers.get("user-agent", "")
        if not self._is_safe_user_agent(user_agent):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Suspicious user agent"
            )
        
        # Check for suspicious patterns
        await self._check_suspicious_patterns(request)
    
    def _add_security_headers(self, response: Response, request: Request) -> Response:
        """Add security headers to response"""
        
        # Add standard security headers
        for header, value in SECURITY_HEADERS.items():
            response.headers[header] = value
        
        # Add CSP with nonce for dynamic content
        csp_value = f"default-src 'self'; script-src 'self' 'nonce-{self.csp_nonce}'; style-src 'self' 'nonce-{self.csp_nonce}'"
        response.headers["Content-Security-Policy"] = csp_value
        
        # Add X-Request-ID for tracking
        request_id = request.headers.get("X-Request-ID", secrets.token_urlsafe(16))
        response.headers["X-Request-ID"] = request_id
        
        # Remove server identification
        response.headers.pop("Server", None)
        
        # Add cache control for sensitive data
        if self._is_sensitive_endpoint(request.url.path):
            response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, private"
            response.headers["Pragma"] = "no-cache"
            response.headers["Expires"] = "0"
        
        return response
    
    def _is_safe_content_type(self, content_type: str) -> bool:
        """Check if content type is safe"""
        safe_types = [
            "application/json",
            "application/x-www-form-urlencoded",
            "multipart/form-data",
            "text/plain"
        ]
        
        # Check for safe types
        for safe_type in safe_types:
            if safe_type in content_type.lower():
                return True
        
        # Reject dangerous types
        dangerous_types = [
            "text/html",
            "application/xml",
            "text/xml",
            "application/javascript",
            "text/javascript"
        ]
        
        for dangerous_type in dangerous_types:
            if dangerous_type in content_type.lower():
                return False
        
        return True
    
    def _is_safe_user_agent(self, user_agent: str) -> bool:
        """Check if user agent is safe"""
        if not user_agent:
            return False
        
        # Check for suspicious patterns
        suspicious_patterns = [
            r"<script",
            r"javascript:",
            r"data:",
            r"vbscript:",
            r"onload",
            r"onerror",
            r"onclick"
        ]
        
        for pattern in suspicious_patterns:
            if re.search(pattern, user_agent, re.IGNORECASE):
                return False
        
        # Check length (reasonable limit)
        if len(user_agent) > 500:
            return False
        
        return True
    
    async def _check_suspicious_patterns(self, request: Request):
        """Check for suspicious patterns in request"""
        
        # Get request data
        body = await request.body()
        if body:
            try:
                body_str = body.decode('utf-8')
                
                # Check for SQL injection patterns
                sql_patterns = [
                    r"(\bunion\b.*\bselect\b)",
                    r"(\bselect\b.*\bfrom\b.*\bwhere\b)",
                    r"(\bdrop\b.*\btable\b)",
                    r"(\binsert\b.*\binto\b)",
                    r"(\bdelete\b.*\bfrom\b)",
                    r"(\bupdate\b.*\bset\b)"
                ]
                
                for pattern in sql_patterns:
                    if re.search(pattern, body_str, re.IGNORECASE):
                        raise HTTPException(
                            status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Suspicious SQL pattern detected"
                        )
                
                # Check for XSS patterns
                xss_patterns = [
                    r"<script[^>]*>",
                    r"javascript:",
                    r"on\w+\s*=",
                    r"<iframe[^>]*>",
                    r"<object[^>]*>",
                    r"<embed[^>]*>"
                ]
                
                for pattern in xss_patterns:
                    if re.search(pattern, body_str, re.IGNORECASE):
                        raise HTTPException(
                            status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Suspicious XSS pattern detected"
                        )
                
            except UnicodeDecodeError:
                # Binary data - check size
                if len(body) > 10 * 1024 * 1024:  # 10MB
                    raise HTTPException(
                        status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                        detail="Binary data too large"
                    )
    
    def _is_sensitive_endpoint(self, path: str) -> bool:
        """Check if endpoint contains sensitive data"""
        sensitive_patterns = [
            "/auth/",
            "/login",
            "/password",
            "/api-key",
            "/admin",
            "/user",
            "/profile"
        ]
        
        for pattern in sensitive_patterns:
            if pattern in path.lower():
                return True
        
        return False
    
    async def _log_security_event(self, request: Request, response: Response, duration: float):
        """Log security events for monitoring"""
        security_log = {
            "timestamp": datetime.utcnow().isoformat(),
            "request_id": response.headers.get("X-Request-ID", "unknown"),
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "duration_ms": round(duration * 1000, 2),
            "user_agent": request.headers.get("user-agent", ""),
            "ip_address": request.client.host if request.client else "unknown",
            "security_headers": dict(response.headers)
        }
        
        # Log security events (in production, would send to SIEM)
        print(f"[SECURITY] {json.dumps(security_log)}")
    
    async def _log_security_error(self, request: Request, error: str):
        """Log security errors for monitoring"""
        error_log = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": "ERROR",
            "type": "security_error",
            "method": request.method,
            "path": request.url.path,
            "error": error,
            "ip_address": request.client.host if request.client else "unknown",
            "user_agent": request.headers.get("user-agent", "")
        }
        
        # Log security errors (in production, would send to SIEM)
        print(f"[SECURITY ERROR] {json.dumps(error_log)}")

class RateLimiter:
    """Rate limiting implementation"""
    
    def __init__(self):
        self.requests = defaultdict(list)
        self.limits = {
            "default": {"requests": 100, "window": 3600},  # 100 requests per hour
            "auth": {"requests": 10, "window": 300},      # 10 requests per 5 minutes for auth
            "api": {"requests": 1000, "window": 3600}     # 1000 requests per hour for API
        }
    
    def is_rate_limited(self, identifier: str, endpoint_type: str = "default") -> bool:
        """Check if identifier is rate limited"""
        now = datetime.utcnow()
        window = timedelta(seconds=self.limits[endpoint_type]["window"])
        max_requests = self.limits[endpoint_type]["requests"]
        
        # Clean up old requests
        cutoff = now - window
        self.requests[identifier] = [
            timestamp for timestamp in self.requests[identifier] 
            if timestamp > cutoff
        ]
        
        # Check if limit exceeded
        if len(self.requests[identifier]) >= max_requests:
            return True
        
        # Record this request
        self.requests[identifier].append(now)
        return False
    
    def get_retry_after(self, identifier: str, endpoint_type: str = "default") -> int:
        """Get retry after time in seconds"""
        if identifier not in self.requests:
            return 0
        
        window = timedelta(seconds=self.limits[endpoint_type]["window"])
        oldest_request = min(self.requests[identifier])
        retry_after = (oldest_request + window - datetime.utcnow()).total_seconds()
        
        return max(0, int(retry_after))

class SecurityConfig:
    """Security configuration"""
    
    # Rate limiting
    RATE_LIMIT_ENABLED = True
    RATE_LIMIT_DEFAULT = "100/hour"
    RATE_LIMIT_AUTH = "10/5minutes"
    RATE_LIMIT_API = "1000/hour"
    
    # Password policy
    PASSWORD_MIN_LENGTH = 8
    PASSWORD_REQUIRE_UPPERCASE = True
    PASSWORD_REQUIRE_LOWERCASE = True
    PASSWORD_REQUIRE_DIGITS = True
    PASSWORD_REQUIRE_SPECIAL = True
    
    # Session configuration
    SESSION_TIMEOUT = 1800  # 30 minutes
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "strict"
    
    # Token configuration
    ACCESS_TOKEN_EXPIRE_MINUTES = 30
    REFRESH_TOKEN_EXPIRE_DAYS = 7
    TOKEN_ALGORITHM = "HS256"
    
    # Security headers
    SECURITY_HEADERS_ENABLED = True
    CSP_ENABLED = True
    HSTS_ENABLED = True
    
    # Audit and logging
    SECURITY_AUDIT_ENABLED = True
    FAILED_LOGIN_TRACKING = True
    MAX_FAILED_LOGIN_ATTEMPTS = 5
    LOCKOUT_DURATION_MINUTES = 15

# Security utility functions
def generate_secure_token(length: int = 32) -> str:
    """Generate cryptographically secure random token"""
    import secrets
    return secrets.token_urlsafe(length)

def validate_ip_address(ip: str) -> bool:
    """Validate IP address format"""
    import ipaddress
    try:
        ipaddress.ip_address(ip)
        return True
    except ValueError:
        return False

def is_internal_ip(ip: str) -> bool:
    """Check if IP is internal/private"""
    import ipaddress
    try:
        ip_obj = ipaddress.ip_address(ip)
        return ip_obj.is_private or ip_obj.is_loopback
    except ValueError:
        return False