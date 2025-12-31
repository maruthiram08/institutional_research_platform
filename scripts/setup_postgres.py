#!/usr/bin/env python3
"""
PostgreSQL setup script for Institutional Research Platform
This script sets up PostgreSQL when Docker becomes available.
"""

import os
import subprocess
import time
import sys

def check_docker():
    """Check if Docker is available"""
    try:
        result = subprocess.run(["docker", "--version"], capture_output=True, text=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def setup_postgres_with_docker():
    """Setup PostgreSQL using Docker Compose"""
    print("🐳 Setting up PostgreSQL with Docker...")
    
    try:
        # Start PostgreSQL and Redis
        subprocess.run(["docker-compose", "up", "-d"], check=True)
        
        # Wait for PostgreSQL to be ready
        print("⏳ Waiting for PostgreSQL to be ready...")
        max_attempts = 30
        for attempt in range(max_attempts):
            try:
                result = subprocess.run(
                    ["docker-compose", "exec", "-T", "postgres", "pg_isready", "-U", "research_user"],
                    capture_output=True,
                    text=True
                )
                if result.returncode == 0:
                    print("✅ PostgreSQL is ready!")
                    break
            except:
                pass
            
            if attempt < max_attempts - 1:
                time.sleep(2)
                print(f"  Attempt {attempt + 1}/{max_attempts}...")
        else:
            print("❌ PostgreSQL failed to start within timeout")
            return False
        
        # Test connection
        print("🔍 Testing PostgreSQL connection...")
        test_result = subprocess.run(
            ["docker-compose", "exec", "-T", "postgres", "psql", "-U", "research_user", "-d", "institutional_research", "-c", "SELECT version();"],
            capture_output=True,
            text=True
        )
        
        if test_result.returncode == 0:
            print("✅ PostgreSQL connection successful!")
            print("Database version:", test_result.stdout.strip())
            return True
        else:
            print("❌ PostgreSQL connection test failed")
            print("Error:", test_result.stderr)
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"❌ Docker setup failed: {e}")
        return False

def setup_postgres_manual():
    """Manual PostgreSQL setup instructions"""
    print("📋 Manual PostgreSQL Setup Instructions:")
    print("=" * 50)
    
    print("\n1. Install PostgreSQL 16:")
    print("   - macOS: Download from https://www.postgresql.org/download/macosx/")
    print("   - Ubuntu: sudo apt install postgresql-16")
    print("   - Windows: Download installer from postgresql.org")
    
    print("\n2. Start PostgreSQL service:")
    print("   - macOS: brew services start postgresql")
    print("   - Ubuntu: sudo systemctl start postgresql")
    print("   - Windows: Start from Services panel")
    
    print("\n3. Create database and user:")
    print("   sudo -u postgres psql")
    print("   CREATE DATABASE institutional_research;")
    print("   CREATE USER research_user WITH PASSWORD 'research_password';")
    print("   GRANT ALL PRIVILEGES ON DATABASE institutional_research TO research_user;")
    print("   \\q")
    
    print("\n4. Set environment variable:")
    print("   export DATABASE_URL=\"postgresql://research_user:research_password@localhost:5432/institutional_research\"")
    
    print("\n5. Run database initialization:")
    print("   python -c \"from src.database_postgres import init_db; init_db()\"")
    
    print("\n✅ PostgreSQL setup complete!")

def main():
    """Main setup function"""
    print("🚀 PostgreSQL Setup for Institutional Research Platform")
    print("=" * 60)
    
    # Check if Docker is available
    if check_docker():
        print("✅ Docker is available - using Docker Compose setup")
        if setup_postgres_with_docker():
            print("\n🎉 PostgreSQL setup completed successfully with Docker!")
            print("Your database is ready for Sprint 2 development.")
        else:
            print("\n⚠️  Docker setup failed - using manual instructions")
            setup_postgres_manual()
    else:
        print("⚠️  Docker not available - using manual setup instructions")
        setup_postgres_manual()
    
    print("\n📚 Next steps:")
    print("1. Set DATABASE_URL environment variable")
    print("2. Test connection with: python -c \"from src.database_manager import test_connection; test_connection()\"")
    print("3. Continue with Sprint 2 development")

if __name__ == "__main__":
    main()