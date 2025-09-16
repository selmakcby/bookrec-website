#!/bin/bash

# BookRec Startup Script
echo "🚀 Starting BookRec - AI-Powered Book Recommendation Website"
echo "=============================================================="

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js v18 or higher."
    exit 1
fi

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python is not installed. Please install Python v3.8 or higher."
    exit 1
fi

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo "⚠️  Ollama is not installed. AI recommendations will not work."
    echo "   Please install Ollama from https://ollama.com/"
    echo "   Then run: ollama pull llama2"
    echo ""
    echo "   Continuing without Ollama..."
    OLLAMA_AVAILABLE=false
else
    echo "✅ Ollama is installed"
    OLLAMA_AVAILABLE=true
fi

# Install frontend dependencies
echo "📦 Installing frontend dependencies..."
npm install

if [ $? -ne 0 ]; then
    echo "❌ Failed to install frontend dependencies"
    exit 1
fi

echo "✅ Frontend dependencies installed"

# Start backend in background
echo "🐍 Starting backend server..."
cd backend
python3 start_backend.py &
BACKEND_PID=$!
cd ..

# Wait a moment for backend to start
sleep 3

# Check if backend is running
if ! curl -s http://localhost:8000/health > /dev/null; then
    echo "❌ Backend failed to start. Check the backend logs."
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

echo "✅ Backend server started on http://localhost:8000"

# Start frontend
echo "⚛️  Starting frontend development server..."
echo ""
echo "🌐 Application will be available at: http://localhost:3000"
echo "📚 Backend API available at: http://localhost:8000"
echo "📖 API documentation at: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop both servers"

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Stopping servers..."
    kill $BACKEND_PID 2>/dev/null
    echo "✅ Servers stopped"
    exit 0
}

# Set trap to cleanup on script exit
trap cleanup SIGINT SIGTERM

# Start frontend (this will block)
npm run dev

# If we get here, cleanup
cleanup
