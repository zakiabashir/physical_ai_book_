"""
Test script to verify all service connections
"""
import os
import sys
from dotenv import load_dotenv
import psycopg2
from qdrant_client import QdrantClient
import cohere
import requests

# Load environment variables
load_dotenv()

def test_database():
    """Test PostgreSQL connection"""
    try:
        conn = psycopg2.connect(os.getenv('NEON_CONNECTION_STRING'))
        print("✅ PostgreSQL connection successful")
        conn.close()
        return True
    except Exception as e:
        print(f"❌ PostgreSQL connection failed: {e}")
        return False

def test_qdrant():
    """Test Qdrant connection"""
    try:
        client = QdrantClient(
            url=os.getenv('QDRANT_URL'),
            api_key=os.getenv('QDRANT_API_KEY')
        )
        collections = client.get_collections()
        print(f"✅ Qdrant connection successful")
        print(f"   Existing collections: {[c.name for c in collections.collections]}")
        return True
    except Exception as e:
        print(f"❌ Qdrant connection failed: {e}")
        return False

def test_cohere():
    """Test Cohere API connection"""
    try:
        client = cohere.Client(os.getenv('COHERE_API_KEY'))
        models = client.models.list()
        print("✅ Cohere API connection successful")
        print(f"   Available models: {[m.model for m in models[:5]]}")
        return True
    except Exception as e:
        print(f"❌ Cohere API connection failed: {e}")
        return False

def test_gemini():
    """Test Gemini API connection"""
    try:
        response = requests.post(
            f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={os.getenv('GEMINI_API_KEY')}",
            json={
                "contents": [{
                    "parts": [{"text": "Hello"}]
                }]
            }
        )
        if response.status_code == 200:
            print("✅ Gemini API connection successful")
            return True
        else:
            print(f"❌ Gemini API returned status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Gemini API connection failed: {e}")
        return False

def main():
    print("\n=== Physical AI Book - Service Connection Test ===\n")

    print("Testing connections...")
    print("-" * 50)

    results = []
    results.append(test_database())
    results.append(test_qdrant())
    results.append(test_cohere())
    results.append(test_gemini())

    print("-" * 50)
    passed = sum(results)
    total = len(results)

    if passed == total:
        print(f"\n🎉 All tests passed! ({passed}/{total})")
        print("\nYou're ready to run the content ingestion:")
        print("  cd RAG-chatbot && python main_v2.py")
        print("\nAnd start the API server:")
        print("  cd backend && uvicorn app:app --reload")
    else:
        print(f"\n⚠️  {passed}/{total} tests passed")
        print("\nPlease check your environment variables in .env file")
        sys.exit(1)

if __name__ == "__main__":
    main()