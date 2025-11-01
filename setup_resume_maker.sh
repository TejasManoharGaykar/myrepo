#!/bin/bash

# AI Resume Maker Setup Script
# This script sets up the resume maker application

echo "=========================================="
echo "AI Resume Maker Setup"
echo "=========================================="
echo ""

# Check Python installation
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi
echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Install pip if not available
echo "Checking pip installation..."
if ! python3 -m pip --version &> /dev/null; then
    echo "Installing pip..."
    curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
    python3 get-pip.py --user
    rm get-pip.py
fi
echo "✓ pip is available"
echo ""

# Create virtual environment (recommended)
echo "Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Create media directory
echo "Creating media directory..."
mkdir -p media/resumes
echo "✓ Media directory created"
echo ""

# Run migrations
echo "Running database migrations..."
python3 manage.py makemigrations
python3 manage.py migrate
echo "✓ Migrations completed"
echo ""

# Create superuser prompt
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Create a superuser (optional):"
echo "   python3 manage.py createsuperuser"
echo ""
echo "2. Start the development server:"
echo "   python3 manage.py runserver"
echo ""
echo "3. Access the application:"
echo "   - Resume Maker: http://127.0.0.1:8000/resume/"
echo "   - Admin Panel: http://127.0.0.1:8000/admin/"
echo ""
echo "4. (Optional) Set OpenAI API key for enhanced AI:"
echo "   export OPENAI_API_KEY='your-api-key-here'"
echo ""
echo "=========================================="
