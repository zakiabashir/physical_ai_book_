---
ID: 002
TITLE: Textbook Generation Implementation Plan
STAGE: plan
DATE_ISO: 2025-12-09
SURFACE: agent
MODEL: glm-4.6
FEATURE: textbook-generation
BRANCH: master
USER: user
COMMAND: /sp.plan
LABELS: ["implementation-plan", "architecture", "research", "contracts", "data-model"]
LINKS:
  SPEC: specs/textbook-generation/spec.md
  TICKET: null
  ADR: null
  PR: null
FILES_YAML:
  - specs/textbook-generation/plan/plan.md
  - specs/textbook-generation/plan/research.md
  - specs/textbook-generation/plan/data-model.md
  - specs/textbook-generation/plan/contracts/openapi.yaml
  - specs/textbook-generation/plan/quickstart.md
TESTS_YAML: []
PROMPT_TEXT: |
  /sp.plan
  textbook-generation
RESPONSE_TEXT: |
  Created comprehensive implementation plan for textbook-generation feature:

  Phase 0 (Research):
  - Resolved 5 key technical decisions including embedding model (Cohere multilingual v3 replacing OpenAI), vector DB configuration, and chunking strategy
  - Documented detailed research findings with benchmarks and cost analysis
  - Established free-tier compliance strategy with specific service limits

  Phase 1 (Design):
  - Defined complete data model with 7 core entities and database schema
  - Created OpenAPI specification with 8 REST endpoints
  - Generated comprehensive quick start guide
  - Designed system architecture with clear separation of concerns

  All design decisions align with constitution principles and free-tier constraints.
OUTCOME: Implementation plan completed with research, data model, API contracts, and quick start guide
EVALUATION: Successfully completed both Phase 0 and Phase 1 of planning. All unknowns have been resolved through research, and comprehensive design artifacts have been created. The plan maintains alignment with constitutional principles while addressing the technical complexity of integrating multiple services within free-tier limits.
---

# Textbook Generation Implementation Plan

## Summary

Completed comprehensive implementation planning for the AI-native textbook feature, including technical research, system design, and deployment strategy.

## Phase 0: Research Completed

### Key Decisions Made:
1. **Embedding Model**: Cohere embed-multilingual-v3.0 (replacing OpenAI) for multilingual support
2. **Vector DB**: Qdrant Cloud with HNSW indexing (ef=128, m=16)
3. **Chunking**: 512 tokens with 50-token semantic overlap
4. **Retrieval**: Hybrid search (70% semantic, 30% keyword)
5. **Context**: 5 chunks + 3-turn conversation history

### Free-Tier Strategy Confirmed:
- Qdrant: 1GB storage (sufficient for ~200K chunks)
- Neon: 3GB database (expect ~500MB usage)
- Cohere: Cost-effective multilingual embeddings
- All services within budget constraints

## Phase 1: Design Completed

### Data Architecture:
- 7 core entities designed with relationships
- PostgreSQL schema with 6 tables
- Vector database payload structure
- State transitions and validation rules

### API Design:
- 8 REST endpoints documented in OpenAPI 3.0
- Complete request/response schemas
- Error handling and rate limiting
- Authentication via API keys

### Deployment Architecture:
```
Frontend (Docusaurus) ↔ Backend (FastAPI) ↔ Services
                                      ├─ Neon (PostgreSQL)
                                      ├─ Qdrant (Vectors)
                                      ├─ Cohere (Embeddings)
                                      └─ Gemini (Chat)
```

## Artifacts Created

1. **Implementation Plan** (`specs/textbook-generation/plan/plan.md`)
   - Technical context and constitution compliance
   - Research decisions and rationale
   - Architecture overview

2. **Research Document** (`specs/textbook-generation/plan/research.md`)
   - Detailed benchmarks and analysis
   - Service comparison and selection
   - Performance optimization strategies

3. **Data Model** (`specs/textbook-generation/plan/data-model.md`)
   - Entity definitions and relationships
   - Database schema with indexes
   - Validation rules and migrations

4. **API Contracts** (`specs/textbook-generation/plan/contracts/openapi.yaml`)
   - REST API specification
   - Request/response schemas
   - Error definitions and status codes

5. **Quick Start Guide** (`specs/textbook-generation/plan/quickstart.md`)
   - Prerequisites and setup
   - Development environment
   - Deployment instructions
   - Common troubleshooting

## Constitution Compliance

✅ All principles satisfied:
- AI-Native First: RAG integrated throughout
- Free-Tier Architecture: All services within limits
- Simplicity: Minimal dependencies, clear architecture
- Accuracy: Peer review workflow designed
- Fast Iteration: CI/CD pipeline planned
- Pedagogical Excellence: Learning objectives embedded

## Next Steps

Ready to proceed with:
- `/sp.tasks` - Generate detailed implementation tasks
- Begin development following the architecture and contracts defined
- Set up development environment using quick start guide