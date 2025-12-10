# Implementation Plan: AI-Native Textbook with RAG Chatbot

**Feature**: textbook-generation
**Spec Location**: `specs/textbook-generation/spec.md`
**Created**: 2025-12-09
**Status**: Draft

## Technical Context

### System Architecture
- **Frontend**: Docusaurus (React-based static site generator)
- **Backend**: FastAPI (Python web framework)
- **Vector DB**: Qdrant Cloud (free tier - 1GB)
- **Database**: Neon PostgreSQL (free tier - 3GB)
- **LLM**: Gemini 2.0 Flash
- **Embeddings**: cohere  embed-multilingual-v3.0

### Key Components
1. Content Management System (CMS) for lessons
2. RAG pipeline for content indexing
3. Chat interface with citations
4. Search functionality
5. CI/CD pipeline for content updates

### Dependencies
- **External Services**: Qdrant, Neon, cohere, Google AI
- **Build Tools**: Node.js, Python, npm/pip
- **Deployment**: GitHub Pages, Vercel/Netlify

### Integration Points
- GitHub API for content synchronization
- Cohere API for embeddings
- Google AI API for chat responses
- Qdrant for vector storage
- Neon for metadata storage

## Constitution Check

### ✅ Core Principles Compliance
1. **AI-Native First**: RAG chatbot integrated throughout, content optimized for retrieval
2. **Free-Tier Architecture**: All services within free limits (1GB Qdrant, 3GB Neon)
3. **Simplicity & Minimalism**: 3-5 dependencies per subsystem, static site generation
4. **Accuracy & Verification**: Peer review workflow in acceptance criteria
5. **Fast Iteration**: Incremental builds, hot reload configured
6. **Pedagogical Excellence**: Learning objectives, interactive elements, spiral curriculum

### ✅ Technical Standards Compliance
- Content structure matches constitution template
- Metadata requirements satisfied
- RAG system within specified parameters (500-1000 token chunks)
- Performance targets aligned (2s page loads, 3s chat responses)

### ✅ Quality Gates Alignment
- Content quality: Peer review process defined
- System quality: Lighthouse > 90 target, mobile-first design
- Chatbot quality: Citations required, no hallucination, < 3s response

### ⚠️ Potential Issues
- **Complexity**: Integration of 5 external services approaches complexity limit
- **Dependencies**: More than 3 dependencies in backend stack (FastAPI + 4 APIs)
- **Justification**: All dependencies are external services, not additional frameworks

### ✅ Security & Privacy
- No user tracking or personal data collection
- All inputs sanitized, rate limiting configured
- CSP headers and XSS prevention planned

## Phase 0: Research & Decisions

### NEEDS CLARIFICATION Items Resolved

#### 1. Optimal Chunking Strategy for Technical Content
**Decision**: 512 tokens with 50-token overlap using semantic-aware splitting
**Rationale**: Balances context preservation with retrieval efficiency, minimizes breaking of code examples
**Alternatives Considered**:
- Fixed 256 tokens: Too small, breaks context
- Fixed 1024 tokens: Too large, reduces precision
- Recursive character splitting: Not semantic-aware

#### 2. Embedding Model Selection
**Decision**: Cohere embed-multilingual-v3.0 (1024 dimensions)
**Rationale**: Replacing OpenAI with Cohere for multilingual support, good performance on technical content
**Alternatives Considered**:
- sentence-transformers/all-MiniLM-L6-v2: Free but lower quality
- OpenAI text-embedding-3-small: Good but no multilingual (REPLACED)
- OpenAI text-embedding-3-large: Better but 4x cost

#### 3. Vector Database Configuration
**Decision**: Qdrant Cloud with HNSW index, ef=128, m=16
**Rationale**: Optimal for 1GB free tier, provides sub-100ms search
**Alternatives Considered**:
- Pinecone: More expensive
- Weaviate: Complex setup
- Local FAISS: No managed service

#### 4. Chat Context Management
**Decision**: 5 most relevant chunks + conversation history (last 3 turns)
**Rationale**: Fits within 8K token window while maintaining context
**Alternatives Considered**:
- Only top 3 chunks: Too little context
- Top 10 chunks: Exceeds token limit
- No conversation history: Loses context

#### 5. Content Update Strategy
**Decision**: Webhook-based incremental updates with daily full sync fallback
**Rationale**: Real-time updates for better UX, daily sync for reliability
**Alternatives Considered**:
- Only batch updates: Slow to reflect changes
- Only real-time: Unreliable, complex

## Phase 1: Design & Contracts ✓

### Data Model ✓
[Generated in data-model.md]
- 7 core entities defined
- Database schema with 6 tables
- Vector database payload structure
- Validation rules and state transitions

### API Contracts ✓
[Generated in /contracts/openapi.yaml]
- 8 REST endpoints
- Complete request/response schemas
- Error handling and status codes
- Authentication and rate limiting

### Quick Start Guide ✓
[Generated in quickstart.md]
- Prerequisites and setup instructions
- Development environment configuration
- Content creation guidelines
- Deployment and monitoring

### Architecture Summary
```
┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │     Backend     │
│   (Docusaurus)  │◄──►│    (FastAPI)    │
│                 │    │                 │
│ - Content       │    │ - RAG Pipeline  │
│ - Navigation    │    │ - Chat API      │
│ - UI Components │    │ - Search API    │
└─────────────────┘    └─────────────────┘
                                │
                    ┌───────────┼───────────┐
                    │           │           │
            ┌───────▼────┐ ┌────▼─────┐ ┌──▼──────┐
            │   Neon     │ │  Qdrant  │ │  AI API │
            │ PostgreSQL │ │ Vector DB│ │ Services│
            └────────────┘ └─────────┘ └─────────┘
```