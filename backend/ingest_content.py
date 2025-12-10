"""
Content ingestion script for the Physical AI Book
Integrates with the enhanced RAG chatbot implementation
"""
import os
import sys
from pathlib import Path

from main_v2 import ContentIngester
from database import db
from config import settings
import time

def ingest_book_content():
    """Ingest all book content into the RAG system"""
    print("\n=== Physical AI Book - Content Ingestion ===\n")

    # Update settings to point to frontend content
    settings.sitemap_url = "http://localhost:3000/sitemap.xml"

    # If we're ingesting local files, create a sitemap
    create_local_sitemap()

    # Initialize the content ingester
    ingester = ContentIngester()

    print("Starting content ingestion...")
    print(f"Collection: {settings.collection_name}")
    print(f"Embedding model: {settings.embed_model}")
    print(f"Embedding dimensions: {settings.embed_dimensions}")

    start_time = time.time()

    try:
        # Run the ingestion pipeline
        stats = ingester.ingest_content()

        elapsed_time = time.time() - start_time

        print("\n=== Ingestion Complete! ===")
        print(f"Time taken: {elapsed_time:.2f} seconds")
        print(f"Content items: {stats['total_content']}")
        print(f"Chunks created: {stats['total_chunks']}")
        print(f"Chapters covered: {stats.get('chapters_covered', 0)}")

        return True

    except Exception as e:
        print(f"\n❌ Ingestion failed: {e}")
        return False

def create_local_sitemap():
    """Create a sitemap for local development"""
    frontend_dir = Path("../frontend")
    docs_dir = frontend_dir / "docs"
    sitemap_path = frontend_dir / "static" / "sitemap.xml"

    if not docs_dir.exists():
        print(f"⚠️  Docs directory not found at {docs_dir}")
        return

    # Find all MDX files
    pages = []

    # Introduction
    intro_path = docs_dir / "introduction.md"
    if intro_path.exists():
        pages.append(("introduction", "2025-12-10"))

    # Chapter lessons
    for chapter in range(1, 5):
        chapter_dir = docs_dir / f"chapter-{chapter}"
        if chapter_dir.exists():
            for lesson_file in chapter_dir.glob("lesson-*.mdx"):
                lesson_num = lesson_file.stem.split("-")[1]
                pages.append((
                    f"chapter-{chapter}/lesson-{lesson_num}",
                    "2025-12-10"
                ))

    # Generate XML sitemap
    xml_content = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml_content += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'

    base_url = "http://localhost:3000"
    for page_path, lastmod in pages:
        xml_content += f"""
  <url>
    <loc>{base_url}/{page_path}</loc>
    <lastmod>{lastmod}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>"""

    xml_content += '\n</urlset>'

    # Create static directory if needed
    sitemap_path.parent.mkdir(exist_ok=True)

    # Write sitemap
    with open(sitemap_path, 'w') as f:
        f.write(xml_content)

    print(f"✅ Sitemap created at {sitemap_path}")
    print(f"   Found {len(pages)} pages")

if __name__ == "__main__":
    # Check if environment is configured
    if not all([
        os.getenv('NEON_CONNECTION_STRING'),
        os.getenv('COHERE_API_KEY'),
        os.getenv('QDRANT_URL'),
        os.getenv('QDRANT_API_KEY')
    ]):
        print("\n❌ Missing environment variables!")
        print("\nPlease set up your .env file with:")
        print("  - NEON_CONNECTION_STRING")
        print("  - COHERE_API_KEY")
        print("  - QDRANT_URL")
        print("  - QDRANT_API_KEY")
        print("  - GEMINI_API_KEY")
        sys.exit(1)

    # Run ingestion
    success = ingest_book_content()

    if success:
        print("\n🎉 Your book content is now ready for RAG chat!")
        print("\nNext steps:")
        print("1. Start the API server: cd backend && uvicorn app:app --reload")
        print("2. Start the frontend: cd frontend && npm start")
        print("3. Test the chatbot at http://localhost:3000")
    else:
        print("\n⚠️  Please check the error messages above and try again")