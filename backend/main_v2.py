"""
Enhanced content ingestion pipeline for RAG chatbot
Improved version with better security, error handling, and database integration
"""
import os
import hashlib
import logging
import time
from typing import List, Optional
import xml.etree.ElementTree as ET
import trafilatura
import tiktoken
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct, Filter
import cohere

from config import settings
from database import db


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ContentIngester:
    """Enhanced content ingestion with database tracking"""

    def __init__(self):
        """Initialize the ingester with all required services"""
        self.cohere_client = cohere.Client(settings.cohere_api_key)
        self.qdrant = QdrantClient(
            url=settings.qdrant_url,
            api_key=settings.qdrant_api_key,
        )
        # Initialize tokenizer for accurate token counting
        self.tokenizer = tiktoken.get_encoding("cl100k_base")

    def get_all_urls(self, sitemap_url: str) -> List[str]:
        """Extract all URLs from sitemap with error handling"""
        try:
            logger.info(f"Fetching sitemap from: {sitemap_url}")
            response = requests.get(sitemap_url, timeout=30)
            response.raise_for_status()

            root = ET.fromstring(response.content)
            namespace = {'sitemap': 'http://www.sitemaps.org/schemas/sitemap/0.9'}

            urls = []
            for url in root.findall('.//sitemap:loc', namespace):
                urls.append(url.text)

            logger.info(f"Found {len(urls)} URLs in sitemap")
            return urls

        except Exception as e:
            logger.error(f"Failed to fetch sitemap: {e}")
            raise

    def extract_text_from_url(self, url: str) -> Optional[str]:
        """Extract clean text from URL with retry logic"""
        max_retries = 3

        for attempt in range(max_retries):
            try:
                logger.debug(f"Extracting text from {url} (attempt {attempt + 1})")

                response = requests.get(url, timeout=30)
                response.raise_for_status()

                text = trafilatura.extract(
                    response.text,
                    include_comments=False,
                    include_tables=True,
                    include_formatting=False
                )

                if text and len(text.strip()) > 100:  # Minimum content length
                    return text.strip()
                else:
                    logger.warning(f"Insufficient content from: {url}")
                    return None

            except Exception as e:
                logger.warning(f"Attempt {attempt + 1} failed for {url}: {e}")
                if attempt == max_retries - 1:
                    logger.error(f"Failed to extract text from {url} after {max_retries} attempts")
                time.sleep(2 ** attempt)  # Exponential backoff

        return None

    def chunk_text_semantically(self, text: str) -> List[str]:
        """Split text into chunks with semantic awareness and overlap"""
        if not text:
            return []

        chunks = []
        start = 0

        while start < len(text):
            # Calculate end position
            end = start + settings.max_chunk_chars

            # If we're not at the end, try to split at sentence boundary
            if end < len(text):
                # Look for sentence endings within last 200 characters
                search_text = text[max(start, end - 200):end]
                last_period = search_text.rfind('. ')
                last_newline = search_text.rfind('\n\n')

                if last_period > -1:
                    end = start + (end - len(search_text) + last_period + 1)
                elif last_newline > -1:
                    end = start + (end - len(search_text) + last_newline + 2)

            chunks.append(text[start:end].strip())

            # Calculate next start with overlap
            start = max(0, end - settings.chunk_overlap)

        return [chunk for chunk in chunks if len(chunk) > 50]  # Filter very short chunks

    def count_tokens(self, text: str) -> int:
        """Accurate token counting using tiktoken"""
        return len(self.tokenizer.encode(text))

    def create_hash(self, text: str) -> str:
        """Create SHA-256 hash of text for deduplication"""
        return hashlib.sha256(text.encode('utf-8')).hexdigest()

    def get_embedding(self, text: str) -> List[float]:
        """Get embedding from Cohere with error handling"""
        max_retries = 3

        for attempt in range(max_retries):
            try:
                response = self.cohere_client.embed(
                    model=settings.embed_model,
                    input_type="search_document",
                    texts=[text],
                )
                return response.embeddings[0]

            except Exception as e:
                logger.warning(f"Embedding attempt {attempt + 1} failed: {e}")
                if attempt == max_retries - 1:
                    logger.error(f"Failed to get embedding after {max_retries} attempts")
                    raise
                time.sleep(1)

        raise Exception("Failed to get embedding")

    def create_collection(self):
        """Create or recreate Qdrant collection with proper configuration"""
        try:
            logger.info(f"Creating Qdrant collection: {settings.collection_name}")

            # Delete existing collection if it exists
            try:
                self.qdrant.delete_collection(collection_name=settings.collection_name)
                logger.info("Deleted existing collection")
            except:
                pass  # Collection doesn't exist

            # Create new collection
            self.qdrant.create_collection(
                collection_name=settings.collection_name,
                vectors_config=VectorParams(
                    size=settings.embed_dimensions,
                    distance=Distance.COSINE
                )
            )

            logger.info(f"✅ Created collection '{settings.collection_name}'")

        except Exception as e:
            logger.error(f"Failed to create collection: {e}")
            raise

    def save_chunk_to_qdrant(self, chunk: str, chunk_id: str, metadata: dict):
        """Save chunk to Qdrant with metadata"""
        try:
            vector = self.get_embedding(chunk)

            point = PointStruct(
                id=chunk_id,
                vector=vector,
                payload={
                    **metadata,
                    "text": chunk,
                    "chunk_id": chunk_id,
                    "token_count": self.count_tokens(chunk),
                    "indexed_at": int(time.time())
                }
            )

            self.qdrant.upsert(
                collection_name=settings.collection_name,
                points=[point]
            )

            logger.debug(f"Saved chunk {chunk_id}")

        except Exception as e:
            logger.error(f"Failed to save chunk {chunk_id}: {e}")
            raise

    def is_url_processed(self, url: str) -> bool:
        """Check if URL has already been processed"""
        with db.connection.cursor() as cursor:
            cursor.execute(
                "SELECT id FROM content WHERE url = %s",
                (url,)
            )
            return cursor.fetchone() is not None

    def ingest_content(self):
        """Main ingestion pipeline"""
        logger.info("Starting content ingestion pipeline")

        # Connect to database
        db.connect()

        # Create database tables
        db.create_tables()

        # Create Qdrant collection
        self.create_collection()

        # Get URLs from sitemap
        urls = self.get_all_urls(settings.sitemap_url)
        urls_processed = 0
        chunks_created = 0

        logger.info(f"Processing {len(urls)} URLs")

        for url in urls:
            try:
                # Skip if already processed
                if self.is_url_processed(url):
                    logger.info(f"Skipping already processed: {url}")
                    continue

                logger.info(f"Processing: {url}")

                # Extract text
                text = self.extract_text_from_url(url)
                if not text:
                    continue

                # Insert content record
                content_id = db.insert_content(
                    url=url,
                    title=self._extract_title_from_url(url),
                    content_type='lesson'  # Could be made configurable
                )

                # Chunk text
                chunks = self.chunk_text_semantically(text)
                logger.info(f"Created {len(chunks)} chunks")

                # Save chunks
                for i, chunk in enumerate(chunks):
                    chunk_id = f"{content_id}_{i}"
                    chunk_hash = self.create_hash(chunk)

                    # Save to database
                    chunk_db_id = db.insert_chunk(
                        content_id=content_id,
                        chunk_index=i,
                        text=chunk,
                        token_count=self.count_tokens(chunk),
                        chunk_hash=chunk_hash
                    )

                    if chunk_db_id:  # Only save to Qdrant if not duplicate
                        metadata = {
                            "url": url,
                            "content_id": content_id,
                            "chunk_index": i,
                            "chunk_db_id": chunk_db_id
                        }

                        self.save_chunk_to_qdrant(chunk, chunk_id, metadata)
                        chunks_created += 1

                urls_processed += 1

            except Exception as e:
                logger.error(f"Failed to process {url}: {e}")
                continue

        # Print statistics
        stats = db.get_content_stats()
        logger.info("\n📊 Ingestion Statistics:")
        logger.info(f"  URLs processed: {urls_processed}")
        logger.info(f"  Chunks created: {chunks_created}")
        logger.info(f"  Total content items: {stats['total_content']}")
        logger.info(f"  Total chunks in DB: {stats['total_chunks']}")
        logger.info(f"  Chapters covered: {stats.get('chapters_covered', 0)}")

        # Close database connection
        db.close()

        logger.info("\n✅ Ingestion completed successfully!")
        return stats

    def _extract_title_from_url(self, url: str) -> str:
        """Extract title from URL path"""
        # Simple implementation - could be enhanced
        parts = url.strip('/').split('/')
        if parts:
            # Take the last meaningful part
            for part in reversed(parts):
                if part and part != 'docs' and part != 'learn':
                    # Convert kebab-case to title case
                    return ' '.join(word.capitalize() for word in part.replace('-', ' ').split())
        return "Unknown Title"


def main():
    """Run the ingestion pipeline"""
    logger.info("Starting RAG content ingestion v2.0")

    # Create ingester
    ingester = ContentIngester()

    # Run ingestion
    try:
        stats = ingester.ingest_content()
        return stats
    except Exception as e:
        logger.error(f"Ingestion failed: {e}")
        raise


if __name__ == "__main__":
    main()