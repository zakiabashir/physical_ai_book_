---

description: "Task list for AI-Native Textbook with RAG Chatbot implementation"
---

# Tasks: AI-Native Textbook with RAG Chatbot

**Input**: Design documents from `/specs/textbook-generation/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Not explicitly requested in specification - optional

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Frontend**: `frontend/` for Docusaurus React components
- **Backend**: `backend/` for FastAPI Python services
- **Shared**: `docs/` for content, static assets

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure with frontend/ and backend/ directories
- [ ] T002 Initialize frontend Docusaurus project with required plugins
- [ ] T003 Initialize backend FastAPI project with Python dependencies
- [ ] T004 [P] Configure ESLint and Prettier for frontend code formatting
- [ ] T005 [P] Configure Black and isort for backend code formatting
- [ ] T006 [P] Setup Git repository with .gitignore for Node.js and Python
- [ ] T007 Create environment configuration files (.env.example, .env)
- [ ] T008 [P] Setup GitHub repository and enable Pages for frontend deployment

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T009 Setup Neon PostgreSQL database and create initial schema
- [ ] T010 Setup Qdrant Cloud vector database and configure collection
- [ ] T011 [P] Implement database connection pool in backend/src/db/connection.py
- [ ] T012 [P] Implement Cohere API client wrapper in backend/src/services/cohere.py
- [ ] T013 [P] Implement Google AI (Gemini) API client wrapper in backend/src/services/gemini.py
- [ ] T014 Create base Content model in backend/src/models/content.py
- [ ] T015 Create base ContentChunk model in backend/src/models/chunk.py
- [ ] T016 Configure error handling middleware in backend/src/middleware/errors.py
- [ ] T017 Setup logging infrastructure in backend/src/utils/logger.py
- [ ] T018 Create FastAPI application structure in backend/src/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Content Management (Priority: P1) 🎯 MVP

**Goal**: Users can view and navigate structured textbook content

**Independent Test**: Navigate to any lesson and see properly formatted content with code highlighting

### Implementation for User Story 1

- [ ] T019 [P] Create Content entity model in backend/src/models/content.py (extends base)
- [ ] T020 [P] Create ContentMetadata model in backend/src/models/metadata.py
- [ ] T021 [US1] Implement ContentService in backend/src/services/content.py
- [ ] T022 [US1] Create content management API endpoints in backend/src/api/content.py
  - GET /content
  - GET /content/{slug}
- [ ] T023 [US1] Implement content chunking logic in backend/src/utils/chunker.py
- [ ] T024 [US1] Create markdown processor with syntax highlighting in backend/src/utils/markdown.py
- [ ] T025 [P] Create chapter navigation component in frontend/src/components/ChapterNav.tsx
- [ ] T026 [P] Create lesson content component in frontend/src/components/LessonContent.tsx
- [ ] T027 [US1] Configure Docusaurus sidebar auto-generation in frontend/sidebars.js
- [ ] T028 [US1] Create lesson metadata display component in frontend/src/components/LessonMetadata.tsx
- [ ] T029 [US1] Add KaTeX configuration for math rendering in frontend/docusaurus.config.js
- [ ] T030 [US1] Implement dark mode toggle in frontend/src/theme/NavbarItem/Layout.js
- [ ] T031 [US1] Create sample lesson content in docs/chapter-1/lesson-1/
- [ ] T032 [US1] Test content navigation and rendering

**Checkpoint**: At this point, users can navigate and view textbook content

---

## Phase 4: User Story 2 - RAG Chatbot (Priority: P1)

**Goal**: Students can ask questions and receive AI responses with citations

**Independent Test**: Ask a question about lesson content and receive answer with proper citations

### Implementation for User Story 2

- [ ] T033 [P] Create ChatMessage model in backend/src/models/chat.py
- [ ] T034 [P] Create ChatSession model in backend/src/models/chat.py
- [ ] T035 [US2] Implement RAG pipeline in backend/src/services/rag.py
  - Retrieve relevant chunks
  - Generate context for LLM
  - Format response with citations
- [ ] T036 [US2] Create chat API endpoints in backend/src/api/chat.py
  - POST /api/chat
  - GET /api/chat/session/{session_id}
- [ ] T037 [US2] Implement content embedding generation in backend/src/services/embeddings.py
- [ ] T038 [US2] Create hybrid search (semantic + keyword) in backend/src/services/search.py
- [ ] T039 [P] Create floating chat button component in frontend/src/components/ChatButton.tsx
- [ ] T040 [P] Create chat window component in frontend/src/components/ChatWindow.tsx
- [ ] T041 [US2] Implement text selection and "Ask AI" context menu in frontend/src/components/AskAI.tsx
- [ ] T042 [US2] Create citation display component in frontend/src/components/Citation.tsx
- [ ] T043 [US2] Implement chat message state management in frontend/src/hooks/useChat.js
- [ ] T044 [US2] Add rate limiting to chat endpoints in backend/src/middleware/rate_limit.py
- [ ] T045 [US2] Test Q&A with sample content

**Checkpoint**: At this point, users can chat with AI tutor about textbook content

---

## Phase 5: User Story 3 - Search Functionality (Priority: P2)

**Goal**: Users can search across all textbook content efficiently

**Independent Test**: Search for technical terms and receive ranked results with context

### Implementation for User Story 3

- [ ] T046 [P] Create SearchResult model in backend/src/models/search.py
- [ ] T047 [US3] Implement search API endpoint in backend/src/api/search.py
  - POST /api/search
- [ ] T048 [US3] Enhance search with filters (chapter, difficulty, type) in backend/src/services/search.py
- [ ] T049 [P] Create search input component in frontend/src/components/SearchInput.tsx
- [ ] T050 [P] Create search results component in frontend/src/components/SearchResults.tsx
- [ ] T051 [US3] Implement search highlighting in frontend/src/components/SearchHighlight.tsx
- [ ] T052 [US3] Add search to navigation bar in frontend/src/theme/NavbarItem/Search.js
- [ ] T053 [US3] Implement search analytics tracking (optional)
- [ ] T054 [US3] Test search with various query types

**Checkpoint**: At this point, users can search and find relevant content quickly

---

## Phase 6: User Story 4 - Content Updates & CI/CD (Priority: P2)

**Goal**: Content updates are automatically processed and deployed

**Independent Test**: Modify a lesson and see changes reflected within 5 minutes

### Implementation for User Story 4

- [ ] T055 [US4] Create content monitoring service in backend/src/services/content_monitor.py
- [ ] T056 [US4] Implement webhook handler for GitHub push events in backend/src/api/webhooks.py
- [ ] T057 [US4] Create incremental content update pipeline in backend/src/services/content_update.py
- [ ] T058 [US4] Setup GitHub Actions workflow in .github/workflows/deploy.yml
- [ ] T059 [US4] Configure automatic embedding updates on content change
- [ ] T060 [US4] Implement content validation pipeline in backend/src/utils/validation.py
- [ ] T061 [US4] Create deployment status notifications
- [ ] T062 [US4] Test end-to-end content update flow

**Checkpoint**: At this point, content updates are automated and reliable

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T063 [P] Add comprehensive error messages for all API endpoints
- [ ] T064 [P] Implement API health check endpoint in backend/src/api/health.py
- [ ] T065 [P] Add loading states for all frontend components
- [ ] T066 [P] Optimize images and assets for web performance
- [ ] T067 [P] Add favicon and meta tags for SEO
- [ ] T068 [P] Create README.md with quick start instructions
- [ ] T069 [P] Add API documentation with Swagger/OpenAI
- [ ] T070 [P] Configure analytics (anonymous, privacy-compliant)
- [ ] T071 [P] Add browser caching headers
- [ ] T072 [P] Create deployment guide
- [ ] T073 Run accessibility audit (Lighthouse)
- [ ] T074 [P] Add sitemap.xml for search engines
- [ ] T075 Perform final performance optimization

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational - Depends on US1 for content
- **User Story 3 (P2)**: Can start after Foundational - Depends on US1 for content
- **User Story 4 (P2)**: Can start after Foundational - Depends on all content features

### Within Each User Story

- Models before services
- Services before endpoints
- Backend before frontend (for new features)
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel
- US1, US2, US3 can start in parallel once Foundational is complete
- Frontend and backend tasks can be done in parallel by different developers
- All Polish tasks marked [P] can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch all models together:
Task: "Create Content entity model in backend/src/models/content.py"
Task: "Create ContentMetadata model in backend/src/models/metadata.py"

# Launch all frontend components together:
Task: "Create chapter navigation component in frontend/src/components/ChapterNav.tsx"
Task: "Create lesson content component in frontend/src/components/LessonContent.tsx"
Task: "Create lesson metadata display component in frontend/src/components/LessonMetadata.tsx"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Content navigation works
5. Deploy to GitHub Pages

### Incremental Delivery

1. Setup + Foundational → Foundation ready
2. Add User Story 1 → Navigate content → Deploy
3. Add User Story 2 → Chat with AI → Deploy
4. Add User Story 3 → Search content → Deploy
5. Add User Story 4 → Auto-updates → Deploy

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: Content Management (US1)
   - Developer B: RAG Chatbot (US2)
   - Developer C: Search (US3)
3. Stories integrate independently
4. Developer D: CI/CD (US4) - starts after content features stable

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Focus on free-tier compliance throughout
- Monitor usage to stay within limits
- Validate constitution compliance at each checkpoint