"""
Initialize database schema for the Physical AI Book
"""
import os
import sys
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import RealDictCursor

# Load environment variables
load_dotenv()

def create_schema():
    """Create all necessary database tables"""

    conn = None
    try:
        # Connect to database
        conn = psycopg2.connect(os.getenv('NEON_CONNECTION_STRING'))
        conn.autocommit = True

        with conn.cursor(cursor_factory=RealDictCursor) as cursor:
            print("Creating database schema...")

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
            print("  [OK] Table 'content' created")

            # Create content_chunks table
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
            print("  [OK] Table 'content_chunks' created")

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
            print("  [OK] Table 'embeddings' created")

            # Create chat_sessions table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chat_sessions (
                    id SERIAL PRIMARY KEY,
                    session_id VARCHAR(255) UNIQUE NOT NULL,
                    message_count INTEGER DEFAULT 0,
                    last_activity TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            print("  [OK] Table 'chat_sessions' created")

            # Create chat_messages table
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
            print("  [OK] Table 'chat_messages' created")

            # Create search_logs table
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
            print("  [OK] Table 'search_logs' created")

            # Create indexes for better performance
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_content_url ON content(url)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_content_chapter ON content(chapter)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_chunks_content_id ON content_chunks(content_id)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_chunks_hash ON content_chunks(chunk_hash)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_messages_session ON chat_messages(session_id)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_sessions_id ON chat_sessions(session_id)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_search_session ON search_logs(session_id)")

            print("  [OK] Indexes created")

            print("\n✅ Database schema created successfully!")

    except Exception as e:
        print(f"\n❌ Error creating schema: {e}")
        raise

    finally:
        if conn:
            conn.close()

def verify_schema():
    """Verify all tables were created"""
    try:
        conn = psycopg2.connect(os.getenv('NEON_CONNECTION_STRING'))
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT table_name
                FROM information_schema.tables
                WHERE table_schema = 'public'
                ORDER BY table_name
            """)
            tables = cursor.fetchall()

            print("\nDatabase tables:")
            for table in tables:
                print(f"  - {table[0]}")

    except Exception as e:
        print(f"Error verifying schema: {e}")

    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    print("\n=== Physical AI Book - Database Setup ===\n")
    create_schema()
    verify_schema()
    print("\nYou're ready to ingest content!")