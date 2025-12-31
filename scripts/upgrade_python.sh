#!/bin/bash
# Python 3.11+ Upgrade Script for Institutional Research Platform

echo "🚀 Python 3.11+ Upgrade Script"
echo "=============================="

# Check current Python version
echo "📊 Current Python version:"
python3 --version

# Function to install Python 3.11+ based on OS
install_python() {
    echo "📋 Installing Python 3.11+..."
    
    if [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        echo "🍎 Detected macOS"
        
        # Method 1: Try pyenv first
        if command -v pyenv &> /dev/null; then
            echo "Using pyenv to install Python 3.11..."
            pyenv install 3.11.7
            pyenv global 3.11.7
            echo "✅ Python 3.11.7 installed via pyenv"
            return 0
        fi
        
        # Method 2: Download official installer
        echo "Downloading official Python 3.11 installer..."
        curl -O https://www.python.org/ftp/python/3.11.7/python-3.11.7-macos11.pkg
        echo "📦 Python 3.11 installer downloaded"
        echo "Please install the downloaded package manually:"
        echo "sudo installer -pkg python-3.11.7-macos11.pkg -target /"
        
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Linux
        echo "🐧 Detected Linux"
        
        if command -v apt-get &> /dev/null; then
            # Ubuntu/Debian
            echo "Using apt-get to install Python 3.11..."
            sudo apt update
            sudo apt install python3.11 python3.11-venv python3.11-dev
            echo "✅ Python 3.11 installed via apt"
        elif command -v yum &> /dev/null; then
            # CentOS/RHEL
            echo "Using yum to install Python 3.11..."
            sudo yum install python3.11 python3.11-devel
            echo "✅ Python 3.11 installed via yum"
        fi
        
    else
        echo "❓ Unknown OS: $OSTYPE"
        echo "Please install Python 3.11+ manually from https://python.org"
        return 1
    fi
}

# Function to set up new virtual environment
setup_venv() {
    echo "🏗️ Setting up new virtual environment..."
    
    # Create new virtual environment with Python 3.11
    python3.11 -m venv venv-3.11
    
    # Activate new environment
    source venv-3.11/bin/activate
    
    # Upgrade pip
    python -m pip install --upgrade pip
    
    echo "✅ New virtual environment created: venv-3.11"
}

# Function to install dependencies
install_dependencies() {
    echo "📦 Installing dependencies..."
    
    # Install requirements
    pip install -r requirements.txt
    
    # Install DocETL (requires Python 3.10+)
    pip install docetl==0.8.0
    
    echo "✅ Dependencies installed"
}

# Function to verify installation
verify_installation() {
    echo "🔍 Verifying installation..."
    
    # Check Python version
    python_version=$(python3 --version)
    echo "Python version: $python_version"
    
    # Check if it's 3.10+
    if python3 -c "import sys; exit(0 if sys.version_info >= (3, 10) else 1)"; then
        echo "✅ Python 3.10+ confirmed"
        
        # Test DocETL import
        if python3 -c "import docetl; print('DocETL imported successfully')"; then
            echo "✅ DocETL working correctly"
            return 0
        else
            echo "❌ DocETL import failed"
            return 1
        fi
    else
        echo "❌ Python version is not 3.10+"
        return 1
    fi
}

# Function to update environment
update_environment() {
    echo "⚙️ Updating environment configuration..."
    
    # Update .env file
    if [ -f ".env" ]; then
        cp .env .env.backup
        echo "DATABASE_URL=postgresql://research_user:research_password@localhost:5432/institutional_research" >> .env
        echo "✅ Environment variables updated"
    fi
    
    # Update activation script
    echo "echo 'Python 3.11+ environment active'" >> venv-3.11/bin/activate
    
    echo "✅ Environment configuration updated"
}

# Main upgrade process
main() {
    echo "Starting Python 3.11+ upgrade process..."
    
    # Backup current setup
    echo "💾 Creating backup of current setup..."
    cp -r venv venv-3.9-backup 2>/dev/null || echo "No existing venv to backup"
    
    # Install Python 3.11+
    if install_python; then
        echo "✅ Python 3.11+ installed successfully"
        
        # Setup virtual environment
        setup_venv
        
        # Install dependencies
        install_dependencies
        
        # Verify installation
        if verify_installation; then
n            update_environment
            echo ""
            echo "🎉 Python 3.11+ upgrade completed successfully!"
            echo ""
            echo "📚 Next steps:"
            echo "1. Activate new environment: source venv-3.11/bin/activate"
            echo "2. Test the application: python -m uvicorn src.main:app --reload"
            echo "3. Install DocETL and test document processing"
            echo "4. Continue with Sprint 2 development"
            
            # Show new Python version
            echo ""
            echo "New Python version:"
            python3 --version
        else
            echo "❌ Verification failed - please check the installation"
            return 1
        fi
    else
        echo "❌ Python installation failed"
        return 1
    fi
}

# Run main function
echo "Starting Python 3.11+ upgrade for Institutional Research Platform..."
main