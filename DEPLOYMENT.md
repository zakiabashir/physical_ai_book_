# Deployment Guide

This guide covers deploying the Physical AI Book to various platforms.

## Prerequisites

1. All environment variables configured
2. Content ingested into RAG system
3. Tests passing locally

## Frontend Deployment Options

### Option 1: GitHub Pages (Recommended for free hosting)

1. **Enable GitHub Pages**:
   ```bash
   cd frontend
   npm run build
   ```

2. **Configure GitHub Pages**:
   - Go to repository Settings > Pages
   - Source: Deploy from a branch
   - Branch: gh-pages / (root)

3. **Automatic Deployment**:
   - The GitHub workflow automatically deploys on push to main

### Option 2: Vercel

1. **Install Vercel CLI**:
   ```bash
   npm i -g vercel
   ```

2. **Deploy**:
   ```bash
   cd frontend
   vercel --prod
   ```

3. **Environment Variables**:
   - `CHATBOT_ENDPOINT`: Your backend URL
   - `CHATBOT_ENABLED`: `true`

### Option 3: Netlify

1. **Connect Repository**:
   - Link your GitHub repository
   - Build command: `cd frontend && npm run build`
   - Publish directory: `frontend/build`

## Backend Deployment Options

### Option 1: Vercel (Recommended)

1. **Install Vercel CLI**:
   ```bash
   npm i -g vercel
   ```

2. **Deploy**:
   ```bash
   cd backend
   vercel --prod
   ```

3. **Environment Variables**:
   - `NEON_CONNECTION_STRING`
   - `COHERE_API_KEY`
   - `GEMINI_API_KEY`
   - `QDRANT_URL`
   - `QDRANT_API_KEY`

### Option 2: Railway

1. **Install Railway CLI**:
   ```bash
   npm install -g @railway/cli
   ```

2. **Deploy**:
   ```bash
   cd backend
   railway login
   railway init
   railway up
   ```

### Option 3: DigitalOcean App Platform

1. **Create App**:
   - Connect GitHub repository
   - Set build command: `pip install -r requirements.txt`
   - Set run command: `uvicorn app:app --host 0.0.0.0 --port $PORT`

2. **Add Environment Variables** in App Settings

## Database Setup

### Neon PostgreSQL

1. **Create Account**: https://neon.tech
2. **Create Database**:
   - Choose the free tier
   - Select a region closest to your users
3. **Get Connection String**:
   - Dashboard > Connection Details
   - Copy the connection string

### Qdrant Cloud

1. **Create Account**: https://cloud.qdrant.io
2. **Create Cluster**:
   - Free tier (1GB storage)
   - Choose region
3. **Get API Credentials**:
   - Cluster > API Keys
   - Generate new key

## Content Ingestion

After deployment, ingest content:

1. **Update Sitemap URL**:
   ```bash
   # In backend/ingest_content.py
   settings.sitemap_url = "https://your-domain.com/sitemap.xml"
   ```

2. **Run Ingestion**:
   ```bash
   cd backend
   python ingest_content.py
   ```

## Environment Variables Summary

### Frontend
- `CHATBOT_ENDPOINT`: Backend API URL
- `CHATBOT_ENABLED`: Enable/disable chatbot

### Backend
- `NEON_CONNECTION_STRING`: PostgreSQL connection
- `COHERE_API_KEY`: Cohere API key
- `GEMINI_API_KEY`: Google AI API key
- `QDRANT_URL`: Qdrant cluster URL
- `QDRANT_API_KEY`: Qdrant API key
- `EMBED_MODEL`: `embed-multilingual-v3.0`
- `EMBED_DIMENSIONS`: `1024`
- `COLLECTION_NAME`: `humanoid_ai_book`

## Domain Configuration

### Custom Domain (Optional)

1. **Vercel**:
   ```bash
   vercel domains add your-domain.com
   ```

2. **GitHub Pages**:
   - Add CNAME file to `frontend/static/CNAME`
   - Content: `your-domain.com`

3. **DNS Settings**:
   - A record: `185.199.108.153`
   - CNAME: `username.github.io`

## Monitoring and Logs

### Vercel
- Dashboard: https://vercel.com/dashboard
- Real-time logs and metrics

### GitHub Actions
- Repository > Actions tab
- View deployment logs

### Application Monitoring
Consider adding:
- Sentry for error tracking
- LogRocket for user session recording
- Vercel Analytics

## Security Checklist

- [ ] All API keys stored as environment variables
- [ ] HTTPS enabled
- [ ] CORS configured correctly
- [ ] Rate limiting implemented
- [ ] Input validation on API endpoints
- [ ] Content Security Policy (CSP) headers

## Performance Optimization

1. **Frontend**:
   - Enable Gzip compression
   - Use CDN for static assets
   - Optimize images

2. **Backend**:
   - Enable connection pooling
   - Cache frequent queries
   - Use Redis for session storage

## Troubleshooting

### Common Issues

1. **Chatbot not connecting**:
   - Check CORS configuration
   - Verify backend URL
   - Check environment variables

2. **Content not found**:
   - Run ingestion script
   - Check Qdrant connection
   - Verify sitemap URL

3. **Database errors**:
   - Check connection string
   - Verify schema exists
   - Run database setup script

### Getting Help

- Check logs in deployment dashboard
- Review GitHub Actions runs
- Test APIs locally first
- Check environment variable names

## Cost Management

### Current Free Usage

- **Frontend**: GitHub Pages (free)
- **Backend**: Vercel Hobby ($0/month)
- **Database**: Neon Free (3GB)
- **Vector DB**: Qdrant Free (1GB)
- **APIs**: Cohere/Google AI free tiers

### Monitoring Usage

- Track API call limits
- Monitor database storage
- Check vector DB usage
- Watch bandwidth usage

## Rollback Procedure

1. **Frontend**:
   ```bash
   git checkout previous-tag
   npm run build
   # Deploy
   ```

2. **Backend**:
   ```bash
   git checkout previous-tag
   # Redeploy
   ```

3. **Database**:
   - Neon has point-in-time recovery
   - Create backups before major updates