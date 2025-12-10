# Project Structure

## Final Directory Organization

```
physical_ai_book/
├── .github/workflows/          # GitHub Actions CI/CD
├── .specify/                   # Specification templates
├── .gitignore                  # Git ignore rules
├── README.md                   # Project documentation
├── STRUCTURE.md                # This file
├── DEPLOYMENT.md               # Deployment guide
├── start.sh                    # Linux/macOS startup script
├── start.bat                   # Windows startup script
├── .env.example                # Environment variables template
│
├── backend/                    # FastAPI Python backend
│   ├── app.py                  # Main FastAPI application
│   ├── agent_v2.py             # RAG chatbot agent
│   ├── main_v2.py              # Content ingestion pipeline
│   ├── database.py             # PostgreSQL operations
│   ├── config.py               # Configuration management
│   ├── ingest_content.py       # Content ingestion script
│   ├── content_manager.py      # Content management utilities
│   ├── setup_test.py           # Connection testing script
│   ├── database_setup.py       # Database schema setup
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example            # Backend environment template
│   ├── vercel.json             # Vercel deployment config
│   ├── pyproject.toml          # Poetry configuration
│   └── README.md               # Backend documentation
│
├── frontend/                   # Docusaurus React frontend
│   ├── docs/                   # Book content
│   │   ├── introduction.md     # Book introduction
│   │   ├── chapter-1/          # Chapter 1 lessons (4 lessons)
│   │   ├── chapter-2/          # Chapter 2 lessons (3 lessons)
│   │   ├── chapter-3/          # Chapter 3 lessons (3 lessons)
│   │   ├── chapter-4/          # Chapter 4 lessons (4 lessons)
│   │   └── src/                # Lesson assets
│   ├── blog/                   # Blog posts (3 posts)
│   ├── src/                    # React source code
│   │   ├── components/         # React components
│   │   │   └── Chatbot.jsx     # Chatbot component
│   │   ├── css/                # Custom styles
│   │   │   └── custom.css      # Main stylesheet
│   │   └── theme/              # Docusaurus theme
│   │       └── Root.jsx        # Root layout component
│   ├── static/                 # Static assets
│   ├── package.json            # Node.js dependencies
│   ├── docusaurus.config.js    # Docusaurus configuration
│   ├── sidebars.js             # Navigation sidebar
│   ├── .eslintrc.js            # ESLint configuration
│   ├── .prettierrc             # Prettier configuration
│   ├── .gitignore              # Frontend git ignore
│   ├── vercel.json             # Vercel deployment config
│   └── README.md               # Frontend documentation
│
├── specs/                      # Technical specifications
│   └── textbook-generation/    # Textbook feature specs
│       ├── spec.md             # Feature specification
│       ├── plan/               # Implementation plan
│       │   └── plan.md         # Architecture decisions
│       └── tasks.md            # Implementation tasks
│
└── history/                    # Prompt history records
    └── prompts/                # AI interaction history
```

## Key Points

### Backend (All Python files in `/backend`)
- All RAG chatbot code moved from `RAG-chatbot/` to `backend/`
- Main API server: `backend/app.py`
- Chat agent: `backend/agent_v2.py`
- Content ingestion: `backend/main_v2.py`
- Database operations: `backend/database.py`
- Configuration: `backend/config.py`

### Frontend (All web content in `/frontend`)
- Docusaurus configuration: `frontend/docusaurus.config.js`
- Book content: `frontend/docs/`
- Blog posts: `frontend/blog/`
- React components: `frontend/src/components/`
- Chatbot UI: `frontend/src/components/Chatbot.jsx`

### No Files Outside Directories
All project files are now organized within their respective directories:
- Backend: `/backend`
- Frontend: `/frontend`
- Specifications: `/specs`
- History: `/history`

## Quick Commands

### Start Development
```bash
# Windows
start.bat

# Linux/macOS
./start.sh
```

### Install Dependencies
```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd frontend
npm install
```

### Run Content Ingestion
```bash
cd backend
python ingest_content.py
```

### Deploy
- Frontend: GitHub Pages (automatic via Actions)
- Backend: Vercel (vercel.json configured)

All files are properly organized and no files exist outside their designated directories!