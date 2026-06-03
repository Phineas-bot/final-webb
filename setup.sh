#!/bin/bash

# YouthConnex GIS - Development Setup Script

echo "================================"
echo "YouthConnex GIS Setup Script"
echo "================================"
echo ""

# Create environment files
echo "Creating environment files..."
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

# Install Python dependencies (if Python available locally)
if command -v python3 &> /dev/null; then
    echo "Setting up Python virtual environment..."
    cd backend
    python3 -m venv venv
    source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null
    pip install -r requirements.txt
    cd ..
    echo "✓ Python environment ready"
else
    echo "⚠ Python not found in PATH"
fi

# Install Node dependencies
if command -v npm &> /dev/null; then
    echo "Installing frontend dependencies..."
    cd frontend
    npm install
    cd ..
    echo "✓ Frontend dependencies installed"
else
    echo "⚠ Node.js/npm not found in PATH"
fi

echo ""
echo "================================"
echo "Setup Options:"
echo "================================"
echo ""
echo "1. Run with Docker (Recommended)"
echo "   $ docker-compose up -d"
echo ""
echo "2. Run locally:"
echo "   Backend: python -m uvicorn app.main:app --reload"
echo "   Frontend: npm run dev"
echo ""
echo "3. Full setup guide:"
echo "   See: docs/SETUP_GUIDE.md"
echo ""
echo "Access the application:"
echo "  Frontend: http://localhost:3000"
echo "  Backend: http://localhost:8000"
echo "  API Docs: http://localhost:8000/docs"
echo ""
echo "Demo credentials:"
echo "  Username: admin"
echo "  Password: admin123"
echo ""
