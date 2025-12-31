#!/usr/bin/env python3
"""
Sprint 2 Setup Script
Automates the setup of PostgreSQL and Python 3.11 for the Institutional Research Platform
"""

import os
import subprocess
import sys
import time
import platform

def print_header(title):
    """Print formatted header"""
    print(f"\n{'='*60}")
    print(f"🚀 {title}")
    print(f"{'='*60}")

def check_system():
    """Check system information"""
    print_header("System Information")
    print(f"Platform: {platform.system()}")
    print(f"Architecture: {platform.architecture()[0]}")
    print(f"Python Version: {sys.version}")
    print(f"Current Directory: {os.getcwd()}")

def check_prerequisites():
    """Check if prerequisites are met"""
    print_header("Checking Prerequisites")
    
    # Check Python version
    python_version = sys.version_info
    if python_version.major >= 3 and python_version.minor >= 9:
        print(f"✅ Python {python_version.major}.{python_version.minor} detected")
    else:
        print(f"❌ Python 3.9+ required, found {python_version.major}.{python_version.minor}")
        return False
    
    # Check virtual environment
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("✅ Virtual environment activated")
    else:
        print("⚠️  Virtual environment not detected - please activate it first")
    
    return True

def setup_postgresql():
    """Setup PostgreSQL database"""
    print_header("Setting up PostgreSQL")
    
    print("PostgreSQL setup options:")
    print("1. Docker (recommended)")
    print("2. Manual installation")
    print("3. Skip for now (continue with SQLite)")
    
    choice = input("Enter your choice (1-3): ").strip()
    
    if choice == "1":
        return setup_postgres_docker()
    elif choice == "2":
        return setup_postgres_manual()
    else:
        print("⏭️  Skipping PostgreSQL setup - will use SQLite")
        return True

def setup_postgres_docker():
    """Setup PostgreSQL with Docker"""
    try:
        # Check if Docker is available
        result = subprocess.run(["docker", "--version"], capture_output=True, text=True)
        if result.returncode != 0:
            print("❌ Docker not found")
            return False
        
        print("✅ Docker found")
        print("Starting PostgreSQL with Docker Compose...")
        
        # Start PostgreSQL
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
                    
                    # Set environment variable
                    os.environ["DATABASE_URL"] = "postgresql://research_user:research_password@localhost:5432/institutional_research"
                    print("✅ DATABASE_URL environment variable set")
                    return True
            except:
                pass
            
            if attempt < max_attempts - 1:
                time.sleep(2)
                print(f"  Attempt {attempt + 1}/{max_attempts}...")
        
        print("❌ PostgreSQL failed to start within timeout")
        return False
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Docker setup failed: {e}")
        return False

def setup_postgres_manual():
    """Provide manual PostgreSQL setup instructions"""
    print("\n📋 Manual PostgreSQL Setup Instructions:")
    print("=" * 50)
    
    print("\n1. Install PostgreSQL 16:")
    if platform.system() == "Darwin":  # macOS
        print("   - Download from https://www.postgresql.org/download/macosx/")
        print("   - Or use: brew install postgresql@16")
    elif platform.system() == "Linux":
        print("   - Ubuntu/Debian: sudo apt install postgresql-16")
        print("   - CentOS/RHEL: sudo yum install postgresql16")
    else:
        print("   - Download installer from https://www.postgresql.org/download/")
    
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
    
    return True

def setup_python_upgrade():
    """Setup Python 3.11 upgrade"""
    print_header("Setting up Python 3.11 Upgrade")
    
    print("Python 3.11 upgrade options:")
    print("1. pyenv (recommended)")
    print("2. Conda")
    print("3. Manual installation")
    print("4. Skip for now (continue with 3.9)")
    
    choice = input("Enter your choice (1-4): ").strip()
    
    if choice == "1":
        return setup_python_pyenv()
    elif choice == "2":
        return setup_python_conda()
    elif choice == "3":
        return setup_python_manual()
    else:
        print("⏭️  Skipping Python upgrade for now")
        return True

def setup_python_pyenv():
    """Setup Python 3.11 with pyenv"""
    print("Installing pyenv and Python 3.11...")
    
    try:
        # Install pyenv if not already installed
        if not os.path.exists(os.path.expanduser("~/.pyenv")):
            print("Installing pyenv...")
            subprocess.run(["curl", "https://pyenv.run", "|", "bash"], shell=True, check=True)
        
        # Install Python 3.11
        print("Installing Python 3.11.7...")
        subprocess.run(["pyenv", "install", "3.11.7"], check=True)
        
        # Set local Python version
        subprocess.run(["pyenv", "local", "3.11.7"], check=True)
        
        print("✅ Python 3.11 installed successfully!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ pyenv setup failed: {e}")
        return False

def setup_python_conda():
    """Setup Python 3.11 with Conda"""
    print("Setting up Python 3.11 with Conda...")
    print("Please ensure Conda is installed, then run:")
    print("conda create -n institutional-research python=3.11")
    print("conda activate institutional-research")
    return True

def setup_python_manual():
    """Provide manual Python installation instructions"""
    print("\n📋 Manual Python 3.11 Installation:")
    print("=" * 40)
    
    print("\n1. Download Python 3.11 from python.org")
    print("2. Install following platform instructions")
    print("3. Create new virtual environment with Python 3.11:")
    print("   python3.11 -m venv venv-3.11")
    print("   source venv-3.11/bin/activate")
    print("4. Reinstall requirements:")
    print("   pip install -r requirements.txt")
    
    return True

def install_dependencies():
    """Install updated dependencies for Sprint 2"""
    print_header("Installing Sprint 2 Dependencies")
    
    # Install psycopg2 for PostgreSQL
    print("Installing PostgreSQL driver...")
    subprocess.run([sys.executable, "-m", "pip", "install", "psycopg2-binary"], check=True)
    
    # Install other dependencies
    print("Installing other Sprint 2 dependencies...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
    
    print("✅ Dependencies installed successfully!")

def test_setup():
    """Test the complete setup"""
    print_header("Testing Setup")
    
    try:
        # Test database connection
        from src.database_manager import db_manager, init_db
        
        if init_db():
            print("✅ Database connection successful")
            info = db_manager.get_database_info()
            print(f"Database type: {info.get('type', 'unknown')}")
        else:
            print("❌ Database connection failed")
            return False
        
        # Test Python version
        import sys
        print(f"Python version: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
        
        # Test API
        import subprocess
        import time
        import requests
        
        print("Testing API server...")
        server = subprocess.Popen([sys.executable, "-m", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8001"],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        time.sleep(3)
        
        try:
            response = requests.get("http://localhost:8001/health", timeout=5)
            if response.status_code == 200:
                print("✅ API server is working")
                server.terminate()
                return True
            else:
                print(f"❌ API server returned {response.status_code}")
                server.terminate()
                return False
        except Exception as e:
            print(f"❌ API test failed: {e}")
            server.terminate()
            return False
            
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def main():
    """Main setup function"""
    print_header("Sprint 2 Setup - PostgreSQL & Python 3.11")
    
    check_system()
    
    if not check_prerequisites():
        print("❌ Prerequisites not met - please fix before continuing")
        return False
    
    # Setup PostgreSQL
    if not setup_postgresql():
        print("⚠️  PostgreSQL setup skipped - will continue with SQLite")
    
    # Setup Python upgrade
    if not setup_python_upgrade():
        print("⚠️  Python upgrade skipped - will continue with 3.9")
    
    # Install dependencies
    install_dependencies()
    
    # Test setup
    if test_setup():
        print("\n🎉 Sprint 2 setup completed successfully!")
        print("\n📚 Next steps:")
        print("1. Set DATABASE_URL environment variable if using PostgreSQL")
        print("2. Start development server: uvicorn src.main:app --reload")
        print("3. Open http://localhost:8000/docs for API documentation")
        print("4. Continue with Sprint 2 development tasks")
    else:
        print("\n❌ Setup completed with issues - please check the logs above")

if __name__ == "__main__":
    main()