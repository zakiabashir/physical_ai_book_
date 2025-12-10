# Physical AI Book Backend

FastAPI backend for the Physical AI & Humanoid Robotics textbook API.

## Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys and database URLs
   ```

3. **Test connections**:
   ```bash
   python setup_test.py
   ```

4. **Initialize database**:
   ```bash
   python database_setup.py
   ```

5. **Start the server**:
   ```bash
   uvicorn app:app --reload
   ```

## API Endpoints

### Chat Endpoints

- `POST /chat` - Send a message to the RAG chatbot
- `GET /chat/session/{session_id}/history` - Get chat history
- `GET /chat/stats` - Get usage statistics

### Utility Endpoints

- `GET /health` - Health check
- `GET /` - Service information
- `GET /docs` - Interactive API documentation (Swagger)

## Environment Variables

```env
# Database
NEON_CONNECTION_STRING=postgresql://username:password@host:port/database

# API Keys
COHERE_API_KEY=your-cohere-api-key
GEMINI_API_KEY=your-gemini-api-key

# Vector Database
QDRANT_URL=https://your-qdrant-instance-url
QDRANT_API_KEY=your-qdrant-api-key

# Settings
EMBED_MODEL=embed-multilingual-v3.0
EMBED_DIMENSIONS=1024
COLLECTION_NAME=humanoid_ai_book
```

## API Usage Examples

### Chat Request

```bash
curl -X POST "http://localhost:8000/chat" \
     -H "Content-Type: application/json" \
     -d '{
       "message": "What is Physical AI?",
       "session_id": "user-session-123"
     }'
```

### Response

```json
{
  "response": "Physical AI refers to artificial intelligence systems that interact with the physical world through robots and sensors...",
  "sources": [
    {
      "number": 1,
      "text": "Physical AI is the integration of artificial intelligence with physical systems...",
      "url": "https://example.com/chapter-1/lesson-1",
      "chunk_index": 0
    }
  ],
  "session_id": "user-session-123",
  "response_time_ms": 1500,
  "sources_count": 1
}
```

## Database Schema

- `content` - Book content metadata
- `content_chunks` - Text chunks for retrieval
- `embeddings` - Embedding tracking
- `chat_sessions` - User chat sessions
- `chat_messages` - Chat message history
- `search_logs` - Search analytics

## Integration with Frontend

The backend integrates with the Docusaurus frontend through:
1. REST API endpoints for chat functionality
2. CORS configuration for cross-origin requests
3. Session management for persistent conversations

## Deployment

Deploy to Vercel, Netlify, or any Python hosting service:
1. Set environment variables
2. Ensure `app.py` is the entry point
3. Configure Python version (3.8+)

## Testing

Run the test suite:
```bash
python -m pytest tests/
```