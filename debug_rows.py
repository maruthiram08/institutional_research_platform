#!/usr/bin/env python3
"""
Debug database row conversion
"""

from src.database_manager import get_db
from sqlalchemy import text

def debug_rows():
    """Debug database row conversion"""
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
                print(f"Row keys: {row.keys()}")
                print(f"Row as dict: {dict(row)}")
                
                # Try different conversion methods
                try:
                    method1 = dict(row)
                    print(f"Method 1 (dict(row)): {method1}")
                except Exception as e:
                    print(f"Method 1 failed: {e}")
                
                try:
                    method2 = {}
                    for key in row.keys():
                        method2[key] = row[key]
                    print(f"Method 2 (manual): {method2}")
                except Exception as e:
                    print(f"Method 2 failed: {e}")
                    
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
    debug_rows()