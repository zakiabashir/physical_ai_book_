# Production Deployment Checklist

## Pre-Deployment Checklist

### ✅ Environment Setup
- [ ] All environment variables set in production
- [ ] Database connection string updated for production
- [ ] API keys verified for production usage
- [ ] CORS configured for production domain

### ✅ Security
- [ ] API rate limiting configured
- [ ] SSL/TLS enabled (HTTPS)
- [ ] Environment variables secured (not in code)
- [ ] Database connections using SSL
- [ ] API endpoints authenticated if needed

### ✅ Performance
- [ ] Content chunks optimized for search
- [ ] Embeddings cached properly
- [ ] Database indexes created
- [ ] Connection pooling configured
- [ ] CDN configured for static assets

### ✅ Testing
- [ ] All API endpoints tested
- [ ] Chat functionality working
- [ ] Search returning relevant results
- [ ] Content properly indexed
- [ ] Error handling verified

## Deployment Steps

### 1. Frontend Deployment (Vercel/GitHub Pages)

```bash
# Build frontend
cd frontend
npm run build

# Deploy to Vercel
vercel --prod

# OR deploy to GitHub Pages
npm run deploy
```

**Environment Variables for Frontend:**
- `CHATBOT_ENDPOINT`: Your backend URL
- `CHATBOT_ENABLED`: `true`

### 2. Backend Deployment (Vercel/Railway)

```bash
# Deploy to Vercel
cd backend
vercel --prod

# OR deploy to Railway
railway up
```

**Environment Variables for Backend:**
- `NEON_CONNECTION_STRING`
- `COHERE_API_KEY`
- `GEMINI_API_KEY`
- `QDRANT_URL`
- `QDRANT_API_KEY`

### 3. Content Ingestion for Production

```bash
# Update sitemap URL to production
# Edit backend/ingest_content.py
settings.sitemap_url = "https://your-domain.com/sitemap.xml"

# Run ingestion
cd backend
python ingest_content.py
```

## Post-Deployment Verification

### ✅ Health Checks
```bash
# Check frontend
curl https://your-domain.com

# Check backend
curl https://your-api-domain.com/health

# Check API docs
curl https://your-api-domain.com/docs
```

### ✅ Functional Tests
- [ ] Chatbot loads on website
- [ ] Chat responses are working
- [ ] Sources are properly cited
- [ ] Search functionality working
- [ ] Mobile responsiveness verified

### ✅ Monitoring Setup
- [ ] Error tracking configured (Sentry)
- [ ] Logging enabled
- [ ] Performance monitoring
- [ ] API usage tracking

## Production URLs

### Frontend
- Production: https://physical-ai-book.vercel.app
- Custom domain: https://your-domain.com

### Backend
- Production: https://physical-ai-book-api.vercel.app
- API endpoint: https://physical-ai-book-api.vercel.app/chat

### Database
- Neon PostgreSQL: https://console.neon.tech
- Connection: SSL enabled

### Vector Database
- Qdrant Cloud: https://cloud.qdrant.io
- Collection: `humanoid_ai_book`

## Maintenance Tasks

### Weekly
- [ ] Check API usage limits
- [ ] Monitor error logs
- [ ] Review chat analytics

### Monthly
- [ ] Update content if needed
- [ ] Re-index content
- [ ] Check dependencies for updates

### Quarterly
- [ ] Review and rotate API keys
- [ ] Performance optimization
- [ ] Security audit

## Troubleshooting Production Issues

### Chatbot Not Connecting
1. Check CORS configuration
2. Verify frontend environment variables
3. Check backend health endpoint

### No Search Results
1. Verify Qdrant connection
2. Check collection exists
3. Re-run content ingestion

### Slow Responses
1. Check database connection pooling
2. Monitor API response times
3. Consider caching frequent queries

### High API Costs
1. Monitor usage in dashboards
2. Implement response caching
3. Optimize chunk sizes

## Rollback Plan

### Frontend Rollback
```bash
# Revert to previous commit
git checkout <previous-tag>
npm run build
vercel --prod
```

### Backend Rollback
```bash
# Revert to previous commit
git checkout <previous-tag>
vercel --prod
```

### Data Rollback
- Neon has point-in-time recovery (7 days)
- Qdrant collections can be recreated from backup

## Contact Information

- **Frontend Issues**: Check Vercel dashboard
- **Backend Issues**: Check Vercel logs
- **Database Issues**: Neon console
- **Vector DB Issues**: Qdrant dashboard

## Success Metrics

- ✅ Chatbot responds within 2 seconds
- ✅ Search results are relevant (>80% accuracy)
- ✅ 99.9% uptime
- ✅ All API endpoints functional
- ✅ Mobile users can access chat

Your Physical AI Book is now in production! 🎉