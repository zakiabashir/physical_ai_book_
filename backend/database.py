"""Database operations for RAG chatbot"""
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from typing import List, Optional, Dict, Any
from datetime import datetime
import json
from .config import settings


class DatabaseManager:
    """Manages PostgreSQL operations for storing content metadata"""

    def __init__(self):
        self.connection = None

    def connect(self):
        """Establish database connection"""
        try:
            self.connection = psycopg2.connect(settings.neon_connection_string)
            self.connection.autocommit = True
            print("✅ Database connection established")
        except Exception as e:
            print(f"❌ Database connection failed: {e}")
            raise

    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            print("Database connection closed")

    def create_tables(self):
        """Create necessary tables if they don't exist"""
        with self.connection.cursor(cursor_factory=RealDictCursor) as cursor:
            # Create content table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS content (
                    id SERIAL PRIMARY KEY,
                    url TEXT UNIQUE NOT NULL,
                    title TEXT,
                    content_type VARCHAR(50) DEFAULT 'lesson',
                    chapter INTEGER,
                    lesson INTEGER,
                    word_count INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Create chunks table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS content_chunks (
                    id SERIAL PRIMARY KEY,
                    content_id INTEGER REFERENCES content(id) ON DELETE CASCADE,
                    chunk_index INTEGER NOT NULL,
                    text TEXT NOT NULL,
                    token_count INTEGER,
                    chunk_hash VARCHAR(64) UNIQUE NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Create embeddings table (for tracking)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS embeddings (
                    id SERIAL PRIMARY KEY,
                    chunk_id INTEGER REFERENCES content_chunks(id) ON DELETE CASCADE,
                    model_name VARCHAR(100) NOT NULL,
                    dimensions INTEGER NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Create chat sessions table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chat_sessions (
                    id SERIAL PRIMARY KEY,
                    session_id VARCHAR(255) UNIQUE NOT NULL,
                    message_count INTEGER DEFAULT 0,
                    last_activity TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Create chat messages table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chat_messages (
                    id SERIAL PRIMARY KEY,
                    session_id INTEGER REFERENCES chat_sessions(id) ON DELETE CASCADE,
                    role VARCHAR(20) CHECK (role IN ('user', 'assistant')),
                    content TEXT NOT NULL,
                    sources JSONB,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Create search logs table (optional, for analytics)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS search_logs (
                    id SERIAL PRIMARY KEY,
                    session_id VARCHAR(255),
                    query TEXT NOT NULL,
                    results_count INTEGER,
                    response_time_ms INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            print("✅ Database tables created/verified")

    def insert_content(self, url: str, title: str = None, content_type: str = 'lesson',
                      chapter: int = None, lesson: int = None) -> int:
        """Insert or update content and return content ID"""
        with self.connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO content (url, title, content_type, chapter, lesson)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (url)
                DO UPDATE SET
                    title = EXCLUDED.title,
                    content_type = EXCLUDED.content_type,
                    chapter = EXCLUDED.chapter,
                    lesson = EXCLUDED.lesson,
                    updated_at = CURRENT_TIMESTAMP
                RETURNING id
            """, (url, title, content_type, chapter, lesson))
            result = cursor.fetchone()
            return result['id']

    def insert_chunk(self, content_id: int, chunk_index: int, text: str,
                    token_count: int, chunk_hash: str) -> int:
        """Insert content chunk"""
        with self.connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO content_chunks
                (content_id, chunk_index, text, token_count, chunk_hash)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (chunk_hash) DO NOTHING
                RETURNING id
            """, (content_id, chunk_index, text, token_count, chunk_hash))
            result = cursor.fetchone()
            return result['id'] if result else None

    def get_content_stats(self) -> Dict[str, Any]:
        """Get statistics about ingested content"""
        with self.connection.cursor(cursor_factory=RealDictCursor) as cursor:
            stats = {}

            cursor.execute("SELECT COUNT(*) as total FROM content")
            stats['total_content'] = cursor.fetchone()['total']

            cursor.execute("SELECT COUNT(*) as total FROM content_chunks")
            stats['total_chunks'] = cursor.fetchone()['total']

            cursor.execute("SELECT COUNT(DISTINCT chapter) FROM content WHERE chapter IS NOT NULL")
            stats['chapters_covered'] = cursor.fetchone()['total']

            cursor.execute("""
                SELECT chapter, COUNT(*) as lessons
                FROM content
                WHERE content_type = 'lesson'
                GROUP BY chapter
                ORDER BY chapter
            """)
            stats['lessons_per_chapter'] = {row['chapter']: row['lessons'] for row in cursor.fetchall()}

            return stats

    def create_chat_session(self, session_id: str) -> int:
        """Create a new chat session"""
        with self.connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO chat_sessions (session_id)
                VALUES (%s)
                RETURNING id
            """, (session_id,))
            result = cursor.fetchone()
            return result['id']

    def save_chat_message(self, session_id: int, role: str, content: str,
                          sources: List[Dict] = None) -> int:
        """Save a chat message"""
        with self.connection.cursor() as cursor:
            # Increment message count
            cursor.execute("""
                UPDATE chat_sessions
                SET message_count = message_count + 1,
                    last_activity = CURRENT_TIMESTAMP
                WHERE id = %s
            """, (session_id,))

            # Insert message
            cursor.execute("""
                INSERT INTO chat_messages (session_id, role, content, sources)
                VALUES (%s, %s, %s, %s)
                RETURNING id
            """, (session_id, role, content, json.dumps(sources) if sources else None))
            result = cursor.fetchone()
            return result['id']

    def log_search(self, session_id: str, query: str, results_count: int,
                   response_time_ms: int):
        """Log a search query for analytics"""
        with self.connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO search_logs (session_id, query, results_count, response_time_ms)
                VALUES (%s, %s, %s, %s)
            """, (session_id, query, results_count, response_time_ms))


# Singleton database manager
db = DatabaseManager()