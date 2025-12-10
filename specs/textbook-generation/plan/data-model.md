# Data Model Specification

## Entity Overview

### Core Entities

#### 1. Content
```typescript
interface Content {
  id: string;           // UUID
  type: "lesson" | "blog" | "introduction";
  chapter?: number;     // 1-4 for lessons
  lesson?: number;      // 1-4 for lessons
  title: string;
  slug: string;         // URL-friendly identifier
  metadata: ContentMetadata;
  chunks: ContentChunk[];
  created_at: Date;
  updated_at: Date;
}

interface ContentMetadata {
  duration: string;         // "45 min"
  difficulty: "Beginner" | "Intermediate" | "Advanced";
  prerequisites: string[];
  learning_objectives: string[];
  tags: string[];
  author?: string;          // For blog posts
  publish_date?: Date;      // For blog posts
}
```

#### 2. ContentChunk
```typescript
interface ContentChunk {
  id: string;               // UUID
  content_id: string;       // Foreign key to Content
  chunk_index: number;      // Order within content
  text: string;             // Actual text content
  token_count: number;      // For tracking
  embedding?: number[];     // 1024 dimensions (Cohere)
  section_heading?: string; // For context
  code_blocks: CodeBlock[]; // Embedded code
}
```

#### 3. CodeBlock
```typescript
interface CodeBlock {
  id: string;
  language: "python" | "cpp" | "yaml" | "javascript";
  code: string;
  runnable: boolean;        // Can execute in playground
  test_cases?: TestCase[];  // For verification
}
```

### RAG System Entities

#### 4. SearchResult
```typescript
interface SearchResult {
  chunk_id: string;
  content_id: string;
  score: number;            // 0-1 similarity score
  snippet: string;          // Highlighted text
  context: {
    chapter: number;
    lesson: number;
    section: string;
  };
}
```

#### 5. ChatSession
```typescript
interface ChatSession {
  id: string;
  session_id: string;       // User session identifier (anonymous)
  messages: ChatMessage[];
  created_at: Date;
  last_activity: Date;
}
```

#### 6. ChatMessage
```typescript
interface ChatMessage {
  id: string;
  role: "user" | "assistant";
  content: string;
  sources: SourceReference[];
  timestamp: Date;
}

interface SourceReference {
  chunk_id: string;
  content_id: string;
  chapter: number;
  lesson: number;
  snippet: string;
}
```

### User Analytics (Optional)

#### 7. UserInteraction
```typescript
interface UserInteraction {
  id: string;
  session_id: string;
  type: "page_view" | "search" | "chat" | "code_run";
  content_id?: string;
  query?: string;
  duration?: number;        // Time spent in seconds
  timestamp: Date;
}
```

## Database Schema (PostgreSQL)

### Tables

```sql
-- Content metadata
CREATE TABLE content (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    type VARCHAR(20) NOT NULL CHECK (type IN ('lesson', 'blog', 'introduction')),
    chapter SMALLINT CHECK (chapter BETWEEN 1 AND 4),
    lesson SMALLINT CHECK (lesson BETWEEN 1 AND 4),
    title VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE NOT NULL,
    metadata JSONB NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Content chunks (stored in Qdrant)
CREATE TABLE content_chunks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    content_id UUID NOT NULL REFERENCES content(id) ON DELETE CASCADE,
    chunk_index SMALLINT NOT NULL,
    token_count SMALLINT NOT NULL,
    section_heading VARCHAR(255),
    text_hash VARCHAR(64) UNIQUE NOT NULL, -- For change detection
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(content_id, chunk_index)
);

-- Blog-specific metadata
CREATE TABLE blog_posts (
    content_id UUID PRIMARY KEY REFERENCES content(id) ON DELETE CASCADE,
    author_name VARCHAR(100) NOT NULL,
    publish_date TIMESTAMP WITH TIME ZONE NOT NULL,
    tags TEXT[] NOT NULL
);

-- Chat sessions (anonymous)
CREATE TABLE chat_sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    last_activity TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    message_count INTEGER DEFAULT 0
);

-- Chat messages (limited retention)
CREATE TABLE chat_messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id UUID REFERENCES chat_sessions(id) ON DELETE CASCADE,
    role VARCHAR(20) NOT NULL CHECK (role IN ('user', 'assistant')),
    content TEXT NOT NULL,
    sources JSONB,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Optional: User analytics (anonymous only)
CREATE TABLE user_interactions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id VARCHAR(255) NOT NULL,
    interaction_type VARCHAR(50) NOT NULL,
    content_id UUID REFERENCES content(id),
    query TEXT,
    duration_ms INTEGER,
    metadata JSONB,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

### Indexes

```sql
-- Performance indexes
CREATE INDEX idx_content_type_chapter ON content(type, chapter);
CREATE INDEX idx_content_slug ON content(slug);
CREATE INDEX idx_content_updated ON content(updated_at);

-- Search optimization
CREATE INDEX idx_chat_messages_session_timestamp
ON chat_messages(session_id, timestamp DESC);

-- Analytics (if used)
CREATE INDEX idx_interactions_type_timestamp
ON user_interactions(interaction_type, timestamp DESC);
```

## Vector Database Schema (Qdrant)

### Collection: textbook_chunks

```json
{
  "vectors": {
    "size": 1024,
    "distance": "Cosine"
  },
  "payload_schema": {
    "chunk_id": "keyword",
    "content_id": "keyword",
    "chapter": "integer",
    "lesson": "integer",
    "section": "text",
    "content_type": "keyword",
    "text_preview": "text",
    "token_count": "integer"
  }
}
```

### Payload Structure

```typescript
interface QdrantPayload {
  chunk_id: string;
  content_id: string;
  chapter?: number;
  lesson?: number;
  section?: string;
  content_type: "lesson" | "blog" | "introduction";
  text_preview: string;     // First 100 chars
  token_count: number;
}
```

## State Transitions

### Content Lifecycle
```
Draft → Review → Approved → Published → Archived
  ↓        ↓         ↓          ↓         ↓
[Local] [PR]   [Merge]   [Deploy]  [Delete]
```

### Chat Session States
```
Active → Inactive → Expired
   ↓         ↓         ↓
[<2hr]   [2-24hr]  [>24hr]
```

## Validation Rules

### Content Validation
- Markdown syntax valid
- All links resolve
- Images < 500KB
- Code blocks runnable (if marked)
- Learning objectives measurable

### RAG Validation
- Chunk size: 100-512 tokens
- Overlap: exactly 50 tokens
- No duplicate chunks
- All embeddings within 0.0-1.0 range

### Chat Validation
- Message length: < 2000 characters
- Citation format: [Chapter X, Lesson Y]
- Sources: 3-5 per response
- Response time: < 3 seconds

## Data Migration Strategy

### Initial Load
1. Parse existing markdown files
2. Extract metadata from frontmatter
3. Generate chunks with overlap
4. Create embeddings in batch
5. Populate both databases
6. Verify with sample queries

### Incremental Updates
1. Watch for file changes
2. Detect modified content via hash
3. Process only changed files
4. Update embeddings incrementally
5. Maintain referential integrity

### Backup Strategy
- Daily full backup to S3
- Point-in-time recovery (7 days)
- Export embeddings as JSON
- Version control for content