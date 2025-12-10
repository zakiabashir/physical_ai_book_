# Quick Start Guide: AI-Native Textbook

## Prerequisites

### Required Accounts
1. **GitHub** - For source control and Pages hosting
2. **Qdrant Cloud** - Free tier account (1GB storage)
3. **Neon** - Free tier PostgreSQL (3GB storage)
4. **OpenAI** - API account with billing
5. **Google AI Studio** - For Gemini API access

### Local Development Tools
- Node.js 18+ and npm
- Python 3.9+ and pip
- Git
- VS Code (recommended)

## 1. Project Setup

### Clone Repository
```bash
git clone https://github.com/yourorg/physical-ai-textbook.git
cd physical-ai-textbook
```

### Environment Configuration
Create `.env` file:
```env
# Database
NEON_CONNECTION_STRING=postgresql://user:password@ep-xxx.us-east-2.aws.neon.tech/dbname

# Vector Database
QDRANT_URL=https://xxx.us-east-1-0.aws.cloud.qdrant.io
QDRANT_API_KEY=your-api-key

# AI Services
OPENAI_API_KEY=sk-xxx
GEMINI_API_KEY=AIzaSyxxx

# Development
NODE_ENV=development
EMBEDDING_MODEL=text-embedding-3-small
```

## 2. Frontend Setup (Docusaurus)

### Install Dependencies
```bash
cd frontend
npm install
```

### Configure Docusaurus
Edit `docusaurus.config.js`:
```javascript
module.exports = {
  title: 'Physical AI & Humanoid Robotics',
  tagline: 'An AI-Native Learning Experience',
  url: 'https://yourorg.github.io',
  baseUrl: '/physical-ai-textbook/',

  presets: [
    [
      '@docusaurus/preset-classic',
      {
        docs: {
          sidebarPath: './sidebars.js',
          editUrl: 'https://github.com/yourorg/physical-ai-textbook/tree/main/',
        },
        blog: {
          showReadingTime: true,
          editUrl: 'https://github.com/yourorg/physical-ai-textbook/tree/main/',
        },
      },
    ],
  ],

  themeConfig: {
    navbar: {
      title: 'Physical AI',
      logo: {
        alt: 'Physical AI Logo',
        src: 'img/logo.svg',
      },
      items: [
        {to: '/docs/intro', label: 'Lessons', position: 'left'},
        {to: '/blog', label: 'Blog', position: 'left'},
        {
          href: 'https://github.com/yourorg/physical-ai-textbook',
          label: 'GitHub',
          position: 'right',
        },
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {
          title: 'Learning',
          items: [
            {label: 'Lessons', to: '/docs/intro'},
            {label: 'Blog', to: '/blog'},
          ],
        },
      ],
      copyright: `Built with ❤️ for the Physical AI community`,
    },
  },
};
```

### Run Development Server
```bash
npm run start
```
Visit http://localhost:3000

## 3. Backend Setup (FastAPI)

### Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### requirements.txt
```txt
fastapi==0.104.0
uvicorn[standard]==0.24.0
qdrant-client==1.7.0
openai==1.3.0
google-generativeai==0.3.0
psycopg2-binary==2.9.8
python-dotenv==1.0.0
pydantic==2.5.0
pydantic-settings==2.1.0
python-multipart==0.0.6
```

### Run Development Server
```bash
uvicorn main:app --reload --port 8000
```
API will be available at http://localhost:8000

## 4. Content Creation

### Add New Lesson
1. Create markdown file: `docs/chapter-X/lesson-Y/index.mdx`
2. Add frontmatter:
```yaml
---
title: "Your Lesson Title"
chapter: 1
lesson: 1
duration: "45 min"
difficulty: "Beginner"
prerequisites:
  - "Basic programming"
  - "High school physics"
learningObjectives:
  - "Define Physical AI"
  - "Identify key applications"
tags: ["physical-ai", "foundations"]
---
```

3. Write content:
```markdown
## Overview

Brief introduction...

## Main Content

Your lesson content with code examples:

```python
# Example code
print("Hello, Physical AI!")
```

## Key Concepts

- Concept 1
- Concept 2

## Practice Exercise

Complete this task...
```

## 5. Data Initialization

### Run Setup Script
```bash
cd backend
python scripts/setup_database.py
python scripts/import_content.py
python scripts/generate_embeddings.py
```

### Verify Setup
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "services": {
    "database": {"status": "healthy"},
    "qdrant": {"status": "healthy"},
    "openai": {"status": "healthy"}
  }
}
```

## 6. Testing the Chatbot

### Test API Endpoint
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What is Physical AI?",
    "session_id": "test_session_123"
  }'
```

Expected response with citations:
```json
{
  "response": "Physical AI is the integration of artificial intelligence with physical systems...",
  "sources": [
    {
      "content_id": "uuid",
      "chapter": 1,
      "lesson": 1,
      "snippet": "Physical AI represents the convergence..."
    }
  ],
  "session_id": "test_session_123"
}
```

## 7. Deployment

### Frontend (GitHub Pages)
```bash
cd frontend
npm run build
npm run deploy
```

### Backend (Vercel)
1. Connect your GitHub repository to Vercel
2. Set environment variables in Vercel dashboard
3. Deploy automatically on push to main

### Production Environment Variables
Add these in your deployment platform:
- `NEON_CONNECTION_STRING`
- `QDRANT_URL`
- `QDRANT_API_KEY`
- `OPENAI_API_KEY`
- `GEMINI_API_KEY`
- `NODE_ENV=production`

## 8. CI/CD Pipeline

### GitHub Actions
Create `.github/workflows/deploy.yml`:
```yaml
name: Deploy

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: 18
      - run: npm ci
      - run: npm run test

  build-and-deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Build frontend
        run: |
          cd frontend
          npm ci
          npm run build
      - name: Deploy to GitHub Pages
        uses: peaceiris/actions-gh-pages@v3
        with:
          github_token: ${{ secrets.GITHUB_TOKEN }}
          publish_dir: ./frontend/build
      - name: Update embeddings
        run: |
          cd backend
          pip install -r requirements.txt
          python scripts/update_embeddings.py
```

## 9. Monitoring

### Health Checks
```bash
# Overall system health
curl https://api.yourdomain.com/health

# Detailed stats
curl https://api.yourdomain.com/stats
```

### Free Tier Monitoring
- Check Qdrant usage: `curl $QDRANT_URL/collections/textbook_chunks`
- Monitor Neon storage: Check dashboard
- Track OpenAI usage: Check API usage dashboard

## 10. Common Issues

### Content Not Appearing
1. Check file naming follows pattern
2. Verify frontmatter is valid YAML
3. Run `npm run clear` and restart

### Chatbot Not Working
1. Verify API keys are correct
2. Check service status at `/health`
3. Review logs for specific errors

### Slow Performance
1. Check if embeddings are generated
2. Verify Qdrant index is optimized
3. Consider reducing chunk size

### Exceeding Free Tier
1. Optimize images (WebP format)
2. Clean up old chat sessions
3. Use compression for vectors

## Next Steps

1. **Add Interactive Components**
   - Code playgrounds using CodeSandbox
   - 3D visualizations with Three.js
   - Quiz components with instant feedback

2. **Enhance RAG System**
   - Implement hybrid search
   - Add query expansion
   - Improve chunking strategy

3. **Analytics & Insights**
   - Track user progress
   - Monitor content engagement
   - Identify knowledge gaps

4. **Community Features**
   - Discussion forums
   - Contributor guidelines
   - Peer review system

## Support

- Documentation: https://docs.yourdomain.com
- Issues: https://github.com/yourorg/physical-ai-textbook/issues
- Discussions: https://github.com/yourorg/physical-ai-textbook/discussions