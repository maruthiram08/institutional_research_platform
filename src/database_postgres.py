"""
PostgreSQL database module for Institutional Research Platform
This replaces the SQLite implementation for production use.
"""

from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Float, Boolean, ForeignKey, JSON, ARRAY, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.dialects.postgresql import UUID, JSONB
import uuid
import os
from datetime import datetime

# PostgreSQL connection string
# Format: postgresql://user:password@host:port/database
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://research_user:research_password@localhost:5432/institutional_research"
)

engine = create_engine(
    DATABASE_URL,
    pool_size=20,
    max_overflow=30,
    pool_pre_ping=True,
    pool_recycle=3600,
    echo=False  # Set to True for SQL debugging
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Document(Base):
    """Document metadata and content storage"""
    __tablename__ = "documents"
    __table_args__ = {'schema': 'research'}
    
    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(String(100), unique=True, nullable=False, index=True)
    filename = Column(String(255), nullable=False, index=True)
    content = Column(Text)
    file_type = Column(String(50), index=True)
    file_size = Column(Integer)
    uploaded_at = Column(DateTime(timezone=True), default=datetime.utcnow, index=True)
    status = Column(String(50), default='pending', index=True)
    processing_started_at = Column(DateTime(timezone=True))
    processing_completed_at = Column(DateTime(timezone=True))
    error_message = Column(Text)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    research_data = relationship("ResearchData", back_populates="document", cascade="all, delete-orphan")
    comparison_metrics = relationship("ComparisonMetrics", back_populates="document", cascade="all, delete-orphan")
    processing_logs = relationship("ProcessingLog", back_populates="document", cascade="all, delete-orphan")

class ResearchData(Base):
    """Extracted research information"""
    __tablename__ = "research_data"
    __table_args__ = {'schema': 'research'}
    
    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(String(100), ForeignKey('research.documents.document_id'), nullable=False, index=True)
    rating = Column(String(50), index=True)
    price_target = Column(Float)
    price_target_currency = Column(String(3), default='USD')
    time_horizon = Column(String(50))
    rating_change = Column(String(50))
    rating_rationale = Column(Text)
    investment_commentary = Column(JSONB)
    valuation_framework = Column(JSONB)
    key_arguments = Column(ARRAY(Text))
    risk_factors = Column(JSONB)
    catalysts = Column(JSONB)
    competitive_positioning = Column(Text)
    sector_outlook = Column(Text)
    confidence_score = Column(Float)
    extraction_method = Column(String(100))
    extracted_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    quality_assurance = Column(JSONB)
    overall_quality_score = Column(Float)
    qa_status = Column(String(50), default='pending')
    analyst_name = Column(String(255))
    institution = Column(String(255), index=True)
    publication_date = Column(Date, index=True)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    document = relationship("Document", back_populates="research_data")

class ComparisonMetrics(Base):
    """Peer comparison data"""
    __tablename__ = "comparison_metrics"
    __table_args__ = {'schema': 'research'}
    
    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(String(100), ForeignKey('research.documents.document_id'), nullable=False, index=True)
    table_type = Column(String(100))
    metric_name = Column(String(255), index=True)
    company_ticker = Column(String(20), index=True)
    metric_value = Column(Float)
    unit = Column(String(50))
    peer_average = Column(Float)
    premium_discount_pct = Column(Float)
    calculation_notes = Column(Text)
    confidence_score = Column(Float)
    data_date = Column(Date, index=True)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    
    # Relationships
    document = relationship("Document", back_populates="comparison_metrics")

class ProcessingLog(Base):
    """Audit trail and processing history"""
    __tablename__ = "processing_logs"
    __table_args__ = {'schema': 'research'}
    
    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(String(100), ForeignKey('research.documents.document_id'), nullable=False, index=True)
    processing_stage = Column(String(100))
    status = Column(String(50))
    message = Column(Text)
    error_details = Column(Text)
    processing_time_ms = Column(Integer)
    memory_usage_mb = Column(Float)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    
    # Relationships
    document = relationship("Document", back_populates="processing_logs")

def get_db():
    """Database session generator"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Initialize database with schema and tables"""
    try:
        # Create schema if it doesn't exist
        with engine.connect() as conn:
            conn.execute(text("CREATE SCHEMA IF NOT EXISTS research"))
            conn.commit()
        
        # Create all tables
        Base.metadata.create_all(bind=engine)
        print("✅ PostgreSQL database initialized successfully!")
        print(f"✅ Connected to: {engine.url}")
        return True
    except Exception as e:
        print(f"❌ PostgreSQL initialization failed: {e}")
        return False

def test_connection():
    """Test database connection"""
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version()"))
            version = result.scalar()
            print(f"✅ PostgreSQL connection successful: {version}")
            return True
    except Exception as e:
        print(f"❌ PostgreSQL connection failed: {e}")
        return False

def migrate_from_sqlite(sqlite_path="./research.db"):
    """Migrate data from SQLite to PostgreSQL"""
    import sqlite3
    
    try:
        # Connect to SQLite
        sqlite_conn = sqlite3.connect(sqlite_path)
        sqlite_conn.row_factory = sqlite3.Row
        
        # Get all data from SQLite
        sqlite_docs = sqlite_conn.execute("SELECT * FROM documents").fetchall()
        
        # Create PostgreSQL session
        db = SessionLocal()
        
        migrated_count = 0
        for sqlite_doc in sqlite_docs:
            # Check if document already exists in PostgreSQL
            existing = db.query(Document).filter(Document.document_id == sqlite_doc["document_id"]).first()
            
            if not existing:
                # Create new PostgreSQL document
                pg_doc = Document(
                    document_id=sqlite_doc["document_id"],
                    filename=sqlite_doc["filename"],
                    content=sqlite_doc["content"],
                    file_type=sqlite_doc["file_type"],
                    uploaded_at=sqlite_doc["uploaded_at"],
                    status=sqlite_doc["status"]
                )
                db.add(pg_doc)
                migrated_count += 1
        
        db.commit()
        print(f"✅ Migrated {migrated_count} documents from SQLite to PostgreSQL")
        return migrated_count
        
    except Exception as e:
        print(f"❌ Migration failed: {e}")
        return 0
    finally:
        if 'db' in locals():
            db.close()
        if 'sqlite_conn' in locals():
            sqlite_conn.close()

if __name__ == "__main__":
    if init_db():
        test_connection()
    else:
        print("❌ Database initialization failed")