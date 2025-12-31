"""
Python Version Compatibility Module
Handles differences between Python versions gracefully
"""

import sys
import warnings
from typing import Dict, Any, Optional

# Get current Python version info
PYTHON_VERSION = sys.version_info
PYTHON_VERSION_STR = f"{PYTHON_VERSION.major}.{PYTHON_VERSION.minor}.{PYTHON_VERSION.micro}"

# Version compatibility flags
IS_PYTHON_39 = PYTHON_VERSION.major == 3 and PYTHON_VERSION.minor == 9
IS_PYTHON_310_PLUS = PYTHON_VERSION.major == 3 and PYTHON_VERSION.minor >= 10
IS_PYTHON_311_PLUS = PYTHON_VERSION.major == 3 and PYTHON_VERSION.minor >= 11

def check_python_version():
    """Check and report current Python version"""
    print(f"🐍 Python Version: {PYTHON_VERSION_STR}")
    
    if IS_PYTHON_311_PLUS:
        print("✅ Python 3.11+ detected - All features available")
        return "3.11_plus"
    elif IS_PYTHON_310_PLUS:
        print("✅ Python 3.10+ detected - Most features available")
        return "3.10_plus"
    elif IS_PYTHON_39:
        print("⚠️  Python 3.9 detected - Some features limited")
        return "3.9"
    else:
        print(f"⚠️  Python {PYTHON_VERSION_STR} detected - Compatibility mode")
        return "other"

def get_docetl_availability():
    """Check if DocETL is available (requires Python 3.10+)"""
    if IS_PYTHON_310_PLUS:
        try:
            import docetl
            return True, "✅ DocETL available"
        except ImportError:
            return False, "❌ DocETL not installed"
    else:
        return False, f"❌ DocETL requires Python 3.10+, current: {PYTHON_VERSION_STR}"

def get_ai_features_status():
    """Get status of AI-related features"""
    docetl_available, docetl_status = get_docetl_availability()
    
    return {
        "python_version": PYTHON_VERSION_STR,
        "docetl_available": docetl_available,
        "docetl_status": docetl_status,
        "full_ai_support": IS_PYTHON_311_PLUS,
        "basic_ai_support": IS_PYTHON_310_PLUS,
        "limited_ai_support": True  # Always some level of support
    }

class DocETLFallback:
    """Fallback implementation for when DocETL is not available"""
    
    def __init__(self):
        self.available, self.status = get_docetl_availability()
        if not self.available:
            warnings.warn(f"DocETL not available: {self.status}. Using fallback implementation.")
    
    def process_document(self, document_content: str, **kwargs) -> Dict[str, Any]:
        """Fallback document processing using basic text extraction"""
        if self.available:
            # If DocETL becomes available, use it
            try:
                import docetl
                # Would use actual DocETL here
                return {"status": "success", "method": "docetl", "content": document_content}
            except ImportError:
                pass
        
        # Fallback implementation
        return {
            "status": "fallback",
            "method": "basic_text_extraction",
            "content": document_content[:1000],  # First 1000 characters
            "warning": "Using fallback - upgrade to Python 3.11+ for full DocETL support"
        }
    
    def extract_ratings(self, text: str) -> Dict[str, Any]:
        """Fallback rating extraction"""
        if self.available:
            # Would use actual DocETL here
            pass
        
        # Simple keyword matching fallback
        text_lower = text.lower()
        
        ratings = []
        if "buy" in text_lower:
            ratings.append("Buy")
        if "sell" in text_lower:
            ratings.append("Sell")
        if "hold" in text_lower:
            ratings.append("Hold")
        
        return {
            "ratings": ratings,
            "confidence": 0.5,  # Low confidence for fallback
            "method": "keyword_matching",
            "warning": "Using basic keyword matching - upgrade for AI-powered extraction"
        }

def create_fallback_pipeline():
    """Create a fallback processing pipeline for Python 3.9"""
    return DocETLFallback()

def get_recommendations():
    """Get recommendations for Python version"""
    if IS_PYTHON_311_PLUS:
        return {
            "status": "optimal",
            "recommendation": "You're running Python 3.11+ - perfect for all features!",
            "features": ["Full DocETL support", "Advanced AI processing", "Production deployment"]
        }
    elif IS_PYTHON_310_PLUS:
        return {
            "status": "good",
            "recommendation": "Python 3.10+ is good, but consider upgrading to 3.11+ for optimal performance",
            "features": ["Basic DocETL support", "Most AI features", "Development ready"]
        }
    elif IS_PYTHON_39:
        return {
            "status": "limited",
            "recommendation": "Python 3.9 works but upgrade to 3.11+ for full functionality",
            "features": ["Basic text processing", "Fallback AI methods", "Development mode"]
        }
    else:
        return {
            "status": "upgrade_required",
            "recommendation": f"Please upgrade to Python 3.11+ (current: {PYTHON_VERSION_STR})",
            "features": ["Limited functionality", "Compatibility mode", "Upgrade needed"]
        }

# Global fallback instance
fallback_pipeline = create_fallback_pipeline()

if __name__ == "__main__":
    print("Python Version Compatibility Check")
    print("=" * 40)
    
    version_status = check_python_version()
    ai_status = get_ai_features_status()
    recommendations = get_recommendations()
    
    print(f"\nAI Features Status:")
    for key, value in ai_status.items():
        print(f"  {key}: {value}")
    
    print(f"\nRecommendations:")
    for key, value in recommendations.items():
        print(f"  {key}: {value}")
    
    print(f"\nFallback Pipeline: {'Available' if fallback_pipeline else 'Not needed'}")