# Physical AI & Humanoid Robotics — Essentials Constitution

## Core Principles

### I. AI-Native First
All content is designed from the ground up for AI-enhanced learning. Every lesson includes interactive elements, clear knowledge mapping, and is optimized for RAG (Retrieval-Augmented Generation) systems. The book structure itself serves as training data for the integrated chatbot.

### II. Free-Tier Architecture
The entire system must operate within free-tier limits of all services:
- GitHub Pages for hosting (no custom domains initially)
- Qdrant Cloud free tier (1GB storage)
- Neon PostgreSQL free tier (3GB database, 0.5GB CPU)
- Vercel/Netlify for API endpoints (if needed)
- cohere free tiers for embeddings

### III. Simplicity & Minimalism
Every component must be as simple as possible while maintaining functionality:
- Maximum 3 dependencies per subsystem
- No heavy frameworks or build tools
- Static site generation where possible
- Inline CSS and minimal JavaScript
- Flat file organization for content

### IV. Accuracy & Verification
All technical content must be accurate and verifiable:
- Code examples must be tested
- Mathematical formulas must be correct
- References to real research papers where applicable
- Peer-review process for all lessons

### V. Fast Iteration
Build and deployment times under 2 minutes:
- Incremental builds
- Local development matches production
- No complex compilation steps
- Hot reload for content changes

### VI. Pedagogical Excellence
Content follows proven learning principles:
- Spiral curriculum (concepts revisited with increasing depth)
- Active learning through interactive elements
- Clear learning objectives per lesson
- Knowledge checks and practical exercises

## Technical Standards

### Content Structure
```
/chapter-01/
  /lesson-01/
    index.mdx         # Main lesson content
    assets/           # Images, diagrams
    notebook.ipynb    # Optional Jupyter notebook
    quiz.json         # Knowledge check
  /lesson-02/
  /lesson-03/
```

### Metadata Requirements
Every lesson must include:
```yaml
---
title: "Descriptive Title"
learning_objectives:
  - "Action verb + measurable outcome"
prerequisites:
  - "List required prior knowledge"
estimated_time: "15 min"
difficulty: "Beginner | Intermediate | Advanced"
tags: ["tag1", "tag2"]
last_updated: "YYYY-MM-DD"
---
```

### RAG System Requirements
- Chunk size: 500-1000 tokens with overlap
- Embeddings: cohere embed-multilingual-v3.0 (1024 dimensions)
- Vector database: Qdrant with cosine similarity
- Retrieval: Hybrid search (semantic + keyword)
- Context window: Maximum 8k tokens for responses

## Quality Gates

### Content Quality
1. Technical accuracy verified by subject matter expert
2. All code examples run without errors
3. Mathematical proofs are valid
4. Diagrams are clear and accessible
5. Language is inclusive and unbiased

### System Quality
1. Page load time < 2 seconds
2. Lighthouse score > 90
3. Mobile-first responsive design
4. Accessibility WCAG 2.1 AA compliance
5. SEO optimized with proper meta tags

### Chatbot Quality
1. Answers only from provided text (no hallucination)
2. Citations included for all information
3. Response time < 3 seconds
4. Supports follow-up questions
5. Fallback gracefully when unsure

## Development Workflow

### Content Creation
1. Outline lesson with learning objectives
2. Write content in markdown with interactive elements
3. Create code examples and test them
4. Add knowledge checks and exercises
5. Peer review and technical verification
6. Add to main branch with PR

### System Updates
1. Feature branch for all changes
2. Automated tests on PR
3. Manual review for breaking changes
4. Deploy to preview environment
5. Merge after approval

### Release Process
1. Version follows semantic versioning (MAJOR.MINOR.PATCH)
2. Changelog updated with all changes
3. Tags created for releases
4. Automated deployment to GitHub Pages
5. Post-deployment verification checklist

## Security & Privacy

### Data Protection
- No user tracking or analytics
- All chat queries processed server-side
- No personal data collection
- Optional anonymous usage statistics

### Content Security
- All user inputs sanitized
- Rate limiting on API endpoints
- No file uploads from users
- CSP headers configured

## Governance

### Amendment Process
1. Proposed changes documented in ADR
2. Community discussion period (7 days)
3. Vote by maintainers (simple majority)
4. Update constitution with version bump
5. Migration plan for breaking changes

### Compliance Requirements
- Constitution supersedes all other documentation
- All PRs must verify constitutional compliance
- Complexity must be justified with trade-off analysis
- Use constitution as final arbiter in disputes

## Success Metrics

### Learning Outcomes
- Lesson completion rate > 80%
- Quiz pass rate > 70%
- Student satisfaction > 4.5/5
- Reduced learning time vs traditional materials

### System Performance
- 99.9% uptime
- < 1 second page loads
- < 3 second chat responses
- Zero data breaches

### Community Growth
- Active contributors > 10
- GitHub stars > 100
- Monthly active users > 1000
- Issues resolved < 48 hours

---

**Version**: 1.0.0 | **Ratified**: 2025-12-09 | **Last Amended**: 2025-12-09