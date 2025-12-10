@echo off
REM Physical AI Book - Development Startup Script (Windows)

echo 🚀 Starting Physical AI Book Development Environment
echo ==================================================

REM Check if .env file exists
if not exist ".env" (
    echo ⚠️  .env file not found. Creating from template...
    copy .env.example .env
    echo ✅ Created .env file. Please edit with your API keys.
    echo    Required variables:
    echo    - NEON_CONNECTION_STRING
    echo    - COHERE_API_KEY
    echo    - GEMINI_API_KEY
    echo    - QDRANT_URL
    echo    - QDRANT_API_KEY
    echo.
    echo Press any key to continue after editing .env file...
    pause
)

REM Start backend
echo 📦 Starting backend server...
cd backend

REM Create virtual environment if needed
if not exist "venv" (
    echo Creating Python virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies if needed
if not exist "venv\Lib\site-packages\fastapi" (
    echo Installing Python dependencies...
    pip install -r requirements.txt
)

REM Test database connection
echo Testing database connection...
python setup_test.py

if %errorlevel% neq 0 (
    echo ❌ Backend configuration failed. Please check your .env file
    pause
    exit /b 1
)

echo ✅ Backend services configured
REM Start backend in new window
start "Backend API" cmd /k "uvicorn app:app --reload --port 8000"

REM Start frontend
echo.
echo 🎨 Starting frontend...
cd ..\frontend

REM Install dependencies if needed
if not exist "node_modules" (
    echo Installing Node.js dependencies...
    npm install
)

REM Start frontend
echo ✅ Frontend dependencies installed
start "Frontend" cmd /k "npm start"

echo.
echo ✅ Services started successfully!
echo ===============================
echo Frontend: http://localhost:3000
echo Backend API: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.
echo Close this window to keep services running
echo Press any key to continue...
pause