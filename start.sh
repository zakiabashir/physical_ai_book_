#!/bin/bash

# Physical AI Book - Development Startup Script
echo "🚀 Starting Physical AI Book Development Environment"
echo "=================================================="

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found. Creating from template..."
    cp .env.example .env
    echo "✅ Created .env file. Please edit with your API keys."
    echo "   Required variables:"
    echo "   - NEON_CONNECTION_STRING"
    echo "   - COHERE_API_KEY"
    echo "   - GEMINI_API_KEY"
    echo "   - QDRANT_URL"
    echo "   - QDRANT_API_KEY"
    echo ""
    echo "Press Enter to continue after editing .env file..."
    read
fi

# Start backend
echo "📦 Starting backend server..."
cd backend
source venv/bin/activate 2>/dev/null || python -m venv venv && source venv/bin/activate

# Install dependencies if needed
if [ ! -d "venv" ]; then
    echo "Installing Python dependencies..."
    pip install -r requirements.txt
fi

# Check database connection
echo "Testing database connection..."
python setup_test.py

if [ $? -eq 0 ]; then
    echo "✅ Backend services configured"
    # Start backend in background
    uvicorn app:app --reload --port 8000 &
    BACKEND_PID=$!
    echo "Backend PID: $BACKEND_PID"
else
    echo "❌ Backend configuration failed. Please check your .env file"
    exit 1
fi

# Start frontend
echo ""
echo "🎨 Starting frontend..."
cd ../frontend

# Install dependencies if needed
if [ ! -d "node_modules" ]; then
    echo "Installing Node.js dependencies..."
    npm install
fi

# Start frontend
npm start &
FRONTEND_PID=$!

echo ""
echo "✅ Services started successfully!"
echo "==============================="
echo "Frontend: http://localhost:3000"
echo "Backend API: http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop all services"

# Wait for interrupt
trap "kill $BACKEND_PID $FRONTEND_PID" INT
wait