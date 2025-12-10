# Physical AI & Humanoid Robotics — Essentials

An AI-native textbook featuring integrated RAG chatbot for Physical AI and Humanoid Robotics education.

## Project Structure

```
physical_ai_book/
├── frontend/          # Docusaurus React application
│   ├── docs/         # Book content (Markdown/MDX)
│   ├── blog/         # Blog posts
│   └── src/          # React components and styles
├── backend/          # FastAPI Python application
│   ├── app.py        # Main API server
│   ├── agent_v2.py   # Chat agent with database integration
│   ├── main_v2.py    # Content ingestion pipeline
│   ├── database.py   # PostgreSQL operations
│   ├── config.py     # Configuration management
│   ├── ingest_content.py  # Content ingestion script
│   ├── content_manager.py # Content management utilities
│   └── setup_test.py    # Connection testing script
└── specs/            # Technical specifications
    └── textbook-generation/
```

## Features

- **AI-Native Content**: Optimized for retrieval and conversational interfaces
- **RAG Chatbot**: Context-aware assistance with source citations
- **Progressive Learning**: Spiral curriculum with 4 chapters, 16 lessons
- **Free-Tier Architecture**: Built on free services (Qdrant, Neon, Vercel)
- **Real-time Search**: Semantic and keyword-based content discovery

## Quick Start

### Prerequisites

- Node.js 18+
- Python 3.8+
- PostgreSQL (Neon recommended)
- Qdrant Cloud account

### Setup

1. **Clone and install dependencies**:
   ```bash
   # Frontend
   cd frontend
   npm install

   # Backend
   cd ../backend
   pip install -r requirements.txt
   ```

2. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

3. **Run the applications**:
   ```bash
   # Backend (in one terminal)
   cd backend
   uvicorn app:app --reload

   # Frontend (in another terminal)
   cd frontend
   npm start
   ```

4. **Access the application**:
   - Book: http://localhost:3000
   - API: http://localhost:8000/docs

## Content Ingestion

To populate the RAG database with book content:

```bash
cd backend
python ingest_content.py
```

This will:
- Extract content from the sitemap
- Create semantic chunks with overlap
- Generate embeddings using Cohere
- Store in Qdrant with metadata

## Architecture

- **Frontend**: Docusaurus (React-based static site)
- **Backend**: FastAPI (Python web framework)
- **Vector DB**: Qdrant Cloud (semantic search)
- **Metadata DB**: Neon PostgreSQL (sessions, analytics)
- **LLM**: Gemini 2.0 Flash (chat responses)
- **Embeddings**: Cohere multilingual v3.0 (1024 dimensions)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Deployment

### Frontend (GitHub Pages)
```bash
cd frontend
npm run build
npm run deploy
```

### Backend (Vercel/Netlify)
Connect your repository to Vercel or Netlify and configure environment variables.

## Support

For issues and questions:
- Create an issue on GitHub
- Check the documentation in the `/docs` folder
- Use the integrated chatbot for assistance