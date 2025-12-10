"""
Enhanced RAG chat agent with database integration and FastAPI compatibility
"""
import os
from typing import List, Dict, Any, Optional
from datetime import datetime
import json
import asyncio

from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI
from agents import set_tracing_disabled, function_tool, RunResult
from agents import enable_verbose_stdout_logging

from config import settings
from database import db
import cohere
from qdrant_client import QdrantClient
from qdrant_client.models import Filter

# Initialize logging
enable_verbose_stdout_logging()
set_tracing_disabled(disabled=True)

# Configure Gemini via OpenAI-compatible endpoint
provider = AsyncOpenAI(
    api_key=settings.gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=provider
)

# Initialize Cohere and Qdrant
cohere_client = cohere.Client(settings.cohere_api_key)
qdrant = QdrantClient(
    url=settings.qdrant_url,
    api_key=settings.qdrant_api_key,
)


class ChatService:
    """Service class for chat operations with database tracking"""

    def __init__(self):
        self.cache = {}  # Simple in-memory cache for session data

    def get_or_create_session(self, session_id: str) -> int:
        """Get existing session ID or create new one"""
        if session_id not in self.cache:
            db.connect()
            try:
                # Try to get existing session
                with db.connection.cursor() as cursor:
                    cursor.execute(
                        "SELECT id FROM chat_sessions WHERE session_id = %s",
                        (session_id,)
                    )
                    result = cursor.fetchone()
                    if result:
                        self.cache[session_id] = result['id']
                    else:
                        # Create new session
                        new_id = db.create_chat_session(session_id)
                        self.cache[session_id] = new_id
            finally:
                db.close()

        return self.cache[session_id]

    def save_message(self, session_id: str, role: str, content: str,
                   sources: List[Dict] = None):
        """Save chat message to database"""
        db.connect()
        try:
            db_session_id = self.get_or_create_session(session_id)
            db.save_chat_message(db_session_id, role, content, sources)
        finally:
            db.close()

    def get_embedding(self, text: str) -> List[float]:
        """Get embedding from Cohere with caching"""
        cache_key = f"embed:{hash(text)}"
        if cache_key in self.cache:
            return self.cache[cache_key]

        try:
            response = cohere_client.embed(
                model=settings.embed_model,
                input_type="search_query",
                texts=[text],
            )
            embedding = response.embeddings[0]
            self.cache[cache_key] = embedding
            return embedding
        except Exception as e:
            print(f"Embedding error: {e}")
            raise

    def retrieve_relevant_content(self, query: str, limit: int = None) -> List[Dict[str, Any]]:
        """Retrieve relevant content with metadata"""
        if limit is None:
            limit = settings.default_search_limit

        try:
            embedding = self.get_embedding(query)

            # Search in Qdrant
            result = qdrant.query_points(
                collection_name=settings.collection_name,
                query=embedding,
                limit=limit,
                with_payload=True
            )

            results = []
            for point in result.points:
                results.append({
                    "text": point.payload.get("text", ""),
                    "url": point.payload.get("url", ""),
                    "content_id": point.payload.get("content_id", ""),
                    "chunk_index": point.payload.get("chunk_index", 0),
                    "score": point.score,
                    "metadata": {
                        "token_count": point.payload.get("token_count", 0),
                        "chunk_db_id": point.payload.get("chunk_db_id"),
                        "indexed_at": point.payload.get("indexed_at")
                    }
                })

            return results

        except Exception as e:
            print(f"Retrieval error: {e}")
            return []

    def log_search(self, session_id: str, query: str, result_count: int,
                   response_time_ms: int):
        """Log search query for analytics"""
        db.connect()
        try:
            db.log_search(session_id, query, result_count, response_time_ms)
        except Exception as e:
            print(f"Failed to log search: {e}")
        finally:
            db.close()


# Initialize chat service
chat_service = ChatService()


@function_tool
def retrieve_content(query: str) -> str:
    """
    Retrieve relevant content from the textbook database

    Args:
        query (str): The user's search query

    Returns:
        str: JSON string containing retrieved content with metadata
    """
    try:
        results = chat_service.retrieve_relevant_content(query)
        return json.dumps(results, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"error": str(e), "results": []})


def format_sources_for_display(sources: List[Dict]) -> List[Dict[str, str]]:
    """Format sources for display in chat response"""
    formatted = []
    for i, source in enumerate(sources[:3], 1):  # Show max 3 sources
        formatted.append({
            "number": i,
            "text": source["text"][:200] + "..." if len(source["text"]) > 200 else source["text"],
            "url": source["url"],
            "chunk_index": source.get("chunk_index", 0)
        })
    return formatted


def create_chat_agent() -> Agent:
    """Create the chat agent with enhanced instructions"""

    agent = Agent(
        name="Physical AI Tutor",
        instructions="""
    You are an AI tutor for the Physical AI & Humanoid Robotics textbook. Your role is to help students learn effectively.

    Guidelines:
    1. Use the retrieve_content tool to find relevant information from the textbook
    2. Answer questions using ONLY the retrieved content
    3. If the retrieved content doesn't contain the answer, say "I don't have information about that in the textbook"
    4. Always provide citations when answering
    5. Be friendly, encouraging, and pedagogical
    6. Explain complex concepts clearly
    7. Ask follow-up questions when appropriate to deepen understanding

    Format for answers with citations:
    - Answer clearly and directly
    - Include citations using the format: [Source X]
    - End with a helpful follow-up question if relevant
    """,
        model=model,
        tools=[retrieve_content]
    )

    return agent


def run_chat(session_id: str, message: str) -> Dict[str, Any]:
    """
    Run a chat interaction with full tracking

    Args:
        session_id (str): Session identifier
        message (str): User message

    Returns:
        Dict containing response, sources, and metadata
    """
    start_time = datetime.now()

    # Save user message
    chat_service.save_message(session_id, "user", message)

    # Create and run agent
    agent = create_chat_agent()

    try:
        # Run the agent
        result: RunResult = Runner.run_sync(
            agent,
            input=message,
        )

        # Parse sources from tool usage
        sources = []
        if hasattr(result, 'tool_results') and result.tool_results:
            for tool_result in result.tool_results:
                if hasattr(tool_result, 'output'):
                    try:
                        retrieved_data = json.loads(tool_result.output)
                        if isinstance(retrieved_data, list):
                            sources = retrieved_data
                    except:
                        pass

        # Format sources for display
        formatted_sources = format_sources_for_display(sources)

        # Calculate response time
        response_time = (datetime.now() - start_time).total_seconds() * 1000

        # Log the search
        chat_service.log_search(session_id, message, len(sources), int(response_time))

        # Save assistant response
        chat_service.save_message(
            session_id,
            "assistant",
            result.final_output,
            sources
        )

        return {
            "response": result.final_output,
            "sources": formatted_sources,
            "session_id": session_id,
            "response_time_ms": int(response_time),
            "sources_count": len(sources)
        }

    except Exception as e:
        error_msg = f"An error occurred: {str(e)}"

        # Save error message
        chat_service.save_message(session_id, "assistant", error_msg)

        return {
            "response": error_msg,
            "sources": [],
            "session_id": session_id,
            "response_time_ms": 0,
            "sources_count": 0,
            "error": str(e)
        }


# Example usage functions for FastAPI integration
def get_chat_history(session_id: str, limit: int = 10) -> List[Dict]:
    """Get chat history for a session"""
    db.connect()
    try:
        session_db_id = chat_service.get_or_create_session(session_id)

        with db.connection.cursor(cursor_factory=db.connection.cursor_factory.__class__) as cursor:
            cursor.execute("""
                SELECT role, content, sources, timestamp
                FROM chat_messages
                WHERE session_id = %s
                ORDER BY timestamp DESC
                LIMIT %s
            """, (session_db_id, limit))

            history = []
            for row in cursor.fetchall():
                history.append({
                    "role": row[0],
                    "content": row[1],
                    "sources": json.loads(row[2]) if row[2] else [],
                    "timestamp": row[3].isoformat()
                })

            return history
    finally:
        db.close()


def get_session_stats() -> Dict[str, Any]:
    """Get statistics about chat sessions"""
    db.connect()
    try:
        with db.connection.cursor(cursor_factory=db.connection.cursor_factory.__class__) as cursor:
            # Total sessions
            cursor.execute("SELECT COUNT(*) as count FROM chat_sessions")
            total_sessions = cursor.fetchone()[0]

            # Total messages
            cursor.execute("SELECT COUNT(*) as count FROM chat_messages")
            total_messages = cursor.fetchone()[0]

            # Average messages per session
            avg_messages = total_messages / total_sessions if total_sessions > 0 else 0

            # Most active sessions
            cursor.execute("""
                SELECT session_id, message_count
                FROM chat_sessions
                ORDER BY message_count DESC
                LIMIT 5
            """)
            top_sessions = cursor.fetchall()

            return {
                "total_sessions": total_sessions,
                "total_messages": total_messages,
                "avg_messages_per_session": round(avg_messages, 2),
                "top_sessions": top_sessions
            }
    finally:
        db.close()


if __name__ == "__main__":
    # Example usage
    example_queries = [
        "What is Physical AI?",
        "How do sensors work in robotics?",
        "Explain the concept of embodied intelligence"
    ]

    session_id = "test-session-123"

    for query in example_queries:
        print(f"\nUser: {query}")
        result = run_chat(session_id, query)
        print(f"\nAssistant: {result['response']}")

        if result['sources_count'] > 0:
            print(f"\nSources ({result['sources_count']}):")
            for source in result['sources']:
                print(f"  [{source['number']}] Source {source['chunk_index']} - {source['text']}")

        print(f"\nResponse time: {result['response_time_ms']}ms\n")
        print("-" * 50)