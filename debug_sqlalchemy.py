#!/usr/bin/env python3
"""
Debug SQLAlchemy row conversion properly
"""

from src.database_manager import get_db
from sqlalchemy import text

def debug_sqlalchemy_rows():
    """Debug SQLAlchemy row conversion properly"""
    try:
        db_gen = get_db()
        session = next(db_gen)
        
        with session.begin():
            result = session.execute(text("SELECT * FROM documents LIMIT 1"))
            rows = result.fetchall()
            
            print(f"Found {len(rows)} rows")
            if rows:
                row = rows[0]
                print(f"Row type: {type(row)}")
                print(f"Row attributes: {dir(row)}")
                
                # Use the correct SQLAlchemy method
                if hasattr(row, '_mapping'):
                    row_dict = dict(row._mapping)
                    print(f"Row as dict (using _mapping): {row_dict}")
                else:
                    # Fallback method
                    row_dict = {}
                    for column in result.keys():
                        row_dict[column] = getattr(row, column)
                    print(f"Row as dict (manual): {row_dict}")
                    
        # Close generator
        try:
            next(db_gen)
        except StopIteration:
            pass
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_sqlalchemy_rows()