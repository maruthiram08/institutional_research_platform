"""
Database manager that can handle both SQLite (development) and PostgreSQL (production)
Provides a unified interface for database operations.
"""

import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from typing import Optional, Generator
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DatabaseManager:
    """Unified database manager for SQLite and PostgreSQL"""
    
    def __init__(self):
        self.engine = None
        self.SessionLocal = None
        self.db_type = None
        self._setup_database()
    
    def _setup_database(self):
        """Setup database connection based on environment"""
        
        # Check for PostgreSQL connection first
        postgres_url = os.getenv("DATABASE_URL", "")
        if postgres_url and "postgresql" in postgres_url:
            self._setup_postgres(postgres_url)
        else:
            # Fall back to SQLite for development
            self._setup_sqlite()
    
    def _setup_postgres(self, database_url: str):
        """Setup PostgreSQL connection"""
        try:
            self.engine = create_engine(
                database_url,
                pool_size=20,
                max_overflow=30,
                pool_pre_ping=True,
                pool_recycle=3600,
                echo=False
            )
            self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
            self.db_type = "postgresql"
            logger.info("✅ PostgreSQL database configured")
        except Exception as e:
            logger.error(f"❌ PostgreSQL setup failed: {e}")
            logger.info("Falling back to SQLite...")
            self._setup_sqlite()
    
    def _setup_sqlite(self):
        """Setup SQLite connection for development"""
        try:
            sqlite_path = os.getenv("SQLITE_PATH", "./research.db")
            self.engine = create_engine(
                f"sqlite:///{sqlite_path}",
                connect_args={"check_same_thread": False},
                echo=False
            )
            self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
            self.db_type = "sqlite"
            logger.info(f"✅ SQLite database configured: {sqlite_path}")
        except Exception as e:
            logger.error(f"❌ SQLite setup failed: {e}")
            raise
    
    def get_session(self) -> Generator:
        """Get database session"""
        if not self.SessionLocal:
            raise RuntimeError("Database not configured")
        
        session = self.SessionLocal()
        try:
            yield session
        finally:
            session.close()
    
    def test_connection(self) -> bool:
        """Test database connection"""
        try:
            if self.db_type == "postgresql":
                with self.engine.connect() as conn:
                    result = conn.execute(text("SELECT version()"))
                    version = result.scalar()
                    logger.info(f"✅ PostgreSQL connected: {version}")
                    return True
            else:  # SQLite
                with self.engine.connect() as conn:
                    result = conn.execute(text("SELECT sqlite_version()"))
                    version = result.scalar()
                    logger.info(f"✅ SQLite connected: {version}")
                    return True
        except Exception as e:
            logger.error(f"❌ Database connection failed: {e}")
            return False
    
    def execute_raw_sql(self, sql: str, params: Optional[dict] = None):
        """Execute raw SQL query"""
        try:
            with self.engine.connect() as conn:
                if params:
                    result = conn.execute(text(sql), params)
                else:
                    result = conn.execute(text(sql))
                
                if result.returns_rows:
                    return result.fetchall()
                else:
                    conn.commit()
                    return result.rowcount
        except Exception as e:
            logger.error(f"❌ SQL execution failed: {e}")
            raise
    
    def get_database_info(self) -> dict:
        """Get database information"""
        try:
            if self.db_type == "postgresql":
                with self.engine.connect() as conn:
                    # Get PostgreSQL version
                    version_result = conn.execute(text("SELECT version()"))
                    version = version_result.scalar()
                    
                    # Get database size
                    size_result = conn.execute(text("SELECT pg_database_size(current_database())"))
                    size_bytes = size_result.scalar()
                    size_mb = size_bytes / (1024 * 1024)
                    
                    return {
                        "type": "postgresql",
                        "version": version,
                        "size_mb": round(size_mb, 2),
                        "url": str(self.engine.url)
                    }
            else:  # SQLite
                with self.engine.connect() as conn:
                    version_result = conn.execute(text("SELECT sqlite_version()"))
                    version = version_result.scalar()
                    
                    return {
                        "type": "sqlite",
                        "version": version,
                        "file_path": self.engine.url.database,
                        "url": str(self.engine.url)
                    }
        except Exception as e:
            logger.error(f"❌ Failed to get database info: {e}")
            return {"type": self.db_type, "error": str(e)}
    
    def create_schema(self, schema_name: str = "research"):
        """Create database schema (PostgreSQL only)"""
        if self.db_type != "postgresql":
            logger.warning(f"Schema creation not supported for {self.db_type}")
            return
        
        try:
            with self.engine.connect() as conn:
                conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {schema_name}"))
                conn.commit()
                logger.info(f"✅ Schema '{schema_name}' created/verified")
        except Exception as e:
            logger.error(f"❌ Schema creation failed: {e}")
    
    def migrate_data(self, source_manager: 'DatabaseManager'):
        """Migrate data from another database manager"""
        if self.db_type == source_manager.db_type:
            logger.info("Source and target databases are the same type, no migration needed")
            return 0
        
        logger.info(f"Migrating from {source_manager.db_type} to {self.db_type}")
        
        if self.db_type == "postgresql" and source_manager.db_type == "sqlite":
            return self._migrate_sqlite_to_postgres(source_manager)
        else:
            logger.warning(f"Migration from {source_manager.db_type} to {self.db_type} not implemented")
            return 0
    
    def _migrate_sqlite_to_postgres(self, sqlite_manager: 'DatabaseManager'):
        """Migrate data from SQLite to PostgreSQL"""
        try:
            # This would contain the actual migration logic
            # For now, we'll just return a placeholder
            logger.info("SQLite to PostgreSQL migration would be implemented here")
            return 0
        except Exception as e:
            logger.error(f"❌ Migration failed: {e}")
            return 0

# Global database manager instance
db_manager = DatabaseManager()

def get_db():
    """Get database session (compatibility function)"""
    if not db_manager.SessionLocal:
        raise RuntimeError("Database not configured")
    
    session = db_manager.SessionLocal()
    try:
        yield session
    finally:
        session.close()

def init_db():
    """Initialize database (compatibility function)"""
    try:
        # Create schema for PostgreSQL
        db_manager.create_schema()
        
        # Test connection
        if db_manager.test_connection():
            logger.info("✅ Database initialization successful")
            return True
        else:
            logger.error("❌ Database initialization failed")
            return False
    except Exception as e:
        logger.error(f"❌ Database initialization error: {e}")
        return False