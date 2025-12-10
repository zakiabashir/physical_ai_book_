# Quick Start Guide

## Prerequisites ✅ Completed
Environment variables are configured in `.env.example`:
- ✅ Neon PostgreSQL connection string
- ✅ Cohere API key
- ✅ Gemini API key
- ✅ Qdrant URL and API key

## Step 1: Setup Environment

```bash
# Copy environment variables
cp .env.example .env
cp .env.example backend/.env
```

## Step 2: Install Dependencies

```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd ../frontend
npm install
```

## Step 3: Setup Database

```bash
cd backend
python database_setup.py
```

## Step 4: Test Connections

```bash
cd backend
python setup_test.py
```

You should see:
```
✅ PostgreSQL connection successful
✅ Qdrant connection successful
✅ Cohere API connection successful
✅ Gemini API connection successful
```

## Step 5: Ingest Content

```bash
cd backend
python ingest_content.py
```

This will:
- Process all book content
- Create semantic chunks
- Generate embeddings
- Store in Qdrant

## Step 6: Start Applications

### Option A: Using Startup Scripts
```bash
# Windows
start.bat

# Linux/macOS
./start.sh
```

### Option B: Manual Start
```bash
# Terminal 1 - Backend
cd backend
uvicorn app:app --reload

# Terminal 2 - Frontend
cd frontend
npm start
```

## Step 7: Access the Application

- 📚 **Book**: http://localhost:3000
- 🤖 **API Docs**: http://localhost:8000/docs
- 💬 **Chat**: Click chat button on website
- 🔍 **Health Check**: http://localhost:8000/health

## Troubleshooting

### Backend Issues
```bash
# Check Python version (need 3.8+)
python --version

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check environment variables
python -c "import os; print('NEON:', bool(os.getenv('NEON_CONNECTION_STRING')))"
```

### Frontend Issues
```bash
# Clear node modules
rm -rf node_modules package-lock.json
npm install

# Check Node.js version (need 18+)
node --version
```

### Database Issues
```bash
# Test PostgreSQL connection
cd backend
python -c "import psycopg2; conn = psycopg2.connect(os.getenv('NEON_CONNECTION_STRING')); print('✅ DB Connected')"
```

### Qdrant Issues
```bash
# Test Qdrant connection
cd backend
python -c "from qdrant_client import QdrantClient; client = QdrantClient(url=os.getenv('QDRANT_URL'), api_key=os.getenv('QDRANT_API_KEY')); print('✅ Qdrant Connected')"
```

## Next Steps

1. **Explore the Book**: Browse through 4 chapters and 16 lessons
2. **Test the Chatbot**: Ask questions about the content
3. **Check Analytics**: Visit http://localhost:8000/chat/stats
4. **Deploy to Production**: Follow `DEPLOYMENT.md`

## Development Tips

- **Hot Reload**: Backend auto-restarts on file changes
- **Debug Mode**: Check console for detailed logs
- **Chat Sessions**: Sessions persist in database
- **Content Updates**: Re-run ingest_content.py after content changes

Your Physical AI Book is ready! 🚀