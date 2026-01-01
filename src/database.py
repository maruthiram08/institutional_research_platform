from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Float, text
from sqlalchemy.orm import declarative_base, sessionmaker
import os
from datetime import datetime

# Use SQLite for Sprint 1, PostgreSQL later
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./research.db")

engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Document(Base):
    __tablename__ = "documents"
    
    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(String, unique=True, index=True)
    filename = Column(String, index=True)
    file_path = Column(String)
    file_size = Column(Integer)
    file_type = Column(String)  # pdf, docx, etc.
    content = Column(Text)
    status = Column(String, default="pending")  # pending, processing, completed, failed
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    processing_started_at = Column(DateTime)
    processing_completed_at = Column(DateTime)

class ResearchData(Base):
    __tablename__ = "research_data"
    
    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(Integer, index=True)
    rating = Column(String)  # Buy, Hold, Sell, etc.
    price_target = Column(Float)
    commentary = Column(Text)
    confidence_score = Column(Float)
    extracted_at = Column(DateTime, default=datetime.utcnow)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Create all tables"""
    Base.metadata.create_all(bind=engine)
    print("✅ Database initialized successfully!")

if __name__ == "__main__":
    init_db()