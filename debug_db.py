#!/usr/bin/env python3
"""
Debug script to test database session handling
"""

import asyncio
from src.database_manager import get_db

async def test_db_session():
    """Test database session handling"""
    try:
        # Get the generator
        db_gen = get_db()
        print(f"Generator type: {type(db_gen)}")
        
        # Get the session from generator
        session = next(db_gen)
        print(f"Session type: {type(session)}")
        print(f"Has execute method: {hasattr(session, 'execute')}")
        
        # Test a simple query
        result = session.execute("SELECT 1")
        print(f"Query result: {result.fetchone()}")
        
        # Close the generator
        try:
            next(db_gen)
        except StopIteration:
            print("Generator properly closed")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(test_db_session())