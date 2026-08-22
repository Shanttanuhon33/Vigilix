# MediaStack API - Testing & Implementation Guide 🚀

## ✅ What Has Been Implemented

### Backend Integration ✓
- **MediaStack API client** in `backend/tools.py`
- **Caching system** to avoid rate limits (SQLite)
- **Fallback demo data** when API key is not configured
- **Enhanced logging** to track API calls vs cache hits
- **Error handling** for failed API requests

### Frontend Display ✓
- **News signal cards** properly formatted
- **MediaStack badge** showing source attribution
- **API status indicator** in top navigation bar
- **Real-time status checking** (Live vs Demo mode)
- **Filter by News category** in signal timeline
- **Export news** in digest exports

---

## 🧪 How to Test MediaStack Integration

### 1. Without API Key (Demo Mode)
The system works immediately with demo data:

#### Test Steps:
1. Open http://localhost:3000
2. Search for any domain (e.g., "quantum computing")
3. Look for **NEWS** signals in the feed
4. Click the **API Status** button in top-right
5. Should show: **MediaStack News: Demo**

#### Expected Behavior:
- ✅ News signals appear with synthetic data
- ✅ No API calls made to MediaStack
- ✅ Orange warning badge in API Status
- ✅ Backend logs show: `[WARNING] MediaStack API key not configured`

---

### 2. With API Key (Live Mode)

#### Step 1: Get Your API Key
```
1. Visit: https://mediastack.com/product
2. Sign up for free account
3. Copy your API access key
```

#### Step 2: Configure Environment
Edit `backend/.env`:
```env
MEDIASTACK_API_KEY=your_actual_api_key_here
```

#### Step 3: Restart Backend
The backend must restart to load the new API key:
```powershell
# Backend will auto-restart or manually stop/start
cd backend
python main.py
```

#### Step 4: Test Live API
1. Refresh http://localhost:3000
2. Search for "artificial intelligence"
3. Click **API Status** → Should show **MediaStack News: Live**
4. Look at backend terminal logs:

**Expected Backend Logs:**
```
[API CALL] fetch_news_mediastack for query: 'artificial intelligence'
[MediaStack] Requesting news for: artificial intelligence
[MediaStack] Successfully fetched 5 articles
```

#### Step 5: Verify Real Data
News signals should now show:
- Real article titles from actual news sources
- Actual publication dates
- Real URLs to news articles
- Source names (TechCrunch, Reuters, etc.)

---

## 📊 API Endpoints to Test

### 1. Health Check
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/health"
```

**Expected Response:**
```json
{
  "status": "healthy",
  "service": "AI Research Insights Dashboard API"
}
```

---

### 2. Get All Signals (Including News)
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/signals?query=blockchain" | ConvertTo-Json -Depth 5
```

**Expected Response:**
```json
{
  "query": "blockchain",
  "count": 5,
  "signals": [
    {
      "id": "sig-12345",
      "type": "news",
      "source_name": "MediaStack · TechCrunch",
      "headline": "...",
      "summary": "...",
      "url": "https://..."
    }
  ]
}
```

---

### 3. Filter News Only
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/signals?query=machine-learning&category=news" | ConvertTo-Json -Depth 5
```

**Expected Response:**
Only news-type signals (no papers or patents)

---

### 4. Stream Search (SSE)
This endpoint streams live updates:
```
http://localhost:8000/api/search/stream?query=solid-state-batteries
```

Open in browser to see Server-Sent Events streaming.

---

## 🔍 Frontend Features to Test

### 1. API Status Indicator
**Location:** Top-right corner, next to "LIVE" status

**Click it to see:**
- MediaStack News: Live/Demo/Error
- arXiv Papers: Live
- USPTO Patents: Live

**Demo Mode Indicator:**
- Orange warning badge
- Link to get API key
- Explanation of fallback data

---

### 2. Filter by News Category
**Steps:**
1. On homepage, see filter pills: All | Patents | Papers | **News** | Social
2. Click **News** pill
3. View shows ONLY news signals
4. Counter shows news count

---

### 3. News Signal Cards
**Features to verify:**
- 📰 NEWS badge (orange color)
- Source attribution: "MediaStack · [Source Name]"
- Timestamp (e.g., "2h ago")
- Headline (real article title)
- Summary (article description)
- "WHY THIS MATTERS" AI analysis
- Tags (#MediaStack, #Market Trends)
- Confidence/Urgency/Novelty scores
- External link button (↗) to actual article

---

### 4. Export Digest
**Steps:**
1. Click "Export Digest" in top-right
2. Select format: JSON or TXT
3. Filter by News category
4. Click Export
5. Download should include news signals

---

## 🐛 Troubleshooting

### Issue: API Status Shows "Demo" Even With Key

**Diagnosis:**
```powershell
# Check if backend loaded the API key
cd backend
Get-Content .env
```

**Solutions:**
1. Verify API key has no extra spaces
2. Restart backend server completely
3. Check backend terminal for warnings
4. Verify key is not still "your_mediastack_api_key_here"

---

### Issue: Backend Shows "API Error: Status 401"

**Cause:** Invalid API key

**Solutions:**
1. Verify key on MediaStack dashboard
2. Ensure key is active (not expired)
3. Check you haven't exceeded free tier (500/month)

---

### Issue: Backend Shows "API Error: Status 426"

**Cause:** Free tier requires HTTP, you might be using HTTPS

**Solution:**
The code already uses HTTP (`http://api.mediastack.com`), no change needed.

---

### Issue: No News Results Returned

**Diagnosis:**
Check backend logs:
```
[MediaStack] Successfully fetched 0 articles
```

**Causes:**
1. Search query too specific
2. No recent news for that keyword
3. Language filter (only English)

**Solutions:**
1. Try broader search terms
2. Use common tech keywords
3. Wait - news updates hourly

---

### Issue: Cache Shows Old Data

**Solution:**
Clear the cache database:
```powershell
cd backend
Remove-Item whitespace_finder.db
python main.py
```

---

## 📈 Monitoring API Usage

### Check Cache Hit Rate
Watch backend terminal while searching:

**Cache Hit (Good - No API call):**
```
[CACHE HIT] fetch_news_mediastack for query: 'quantum computing'
```

**API Call (Counted toward limit):**
```
[API CALL] fetch_news_mediastack for query: 'quantum computing'
[MediaStack] Requesting news for: quantum computing
[MediaStack] Successfully fetched 5 articles
```

### Free Tier Limits
- **500 requests/month**
- Cache reduces this significantly
- Each unique search = 1 API call
- Repeated searches = 0 API calls (cached)

---

## 🎯 Test Scenarios

### Scenario 1: Basic News Integration
1. Start both servers
2. Search "artificial intelligence"
3. Verify news signals appear
4. Click external link → Opens real article
5. Click API Status → Shows Live mode

**Success Criteria:**
✅ News cards visible  
✅ Real article URLs work  
✅ MediaStack badge present  
✅ API Status shows Live  

---

### Scenario 2: Fallback Mode
1. Remove API key from `.env`
2. Restart backend
3. Search "blockchain"
4. Verify news still appears (demo data)
5. Click API Status → Shows Demo mode

**Success Criteria:**
✅ Demo news signals appear  
✅ No API errors  
✅ Orange warning in status  
✅ Link to get API key shown  

---

### Scenario 3: Mixed Signals
1. Search "solid-state batteries"
2. Verify ALL signal types appear:
   - 📄 Papers (arXiv)
   - ⚖️ Patents (USPTO)
   - 📰 News (MediaStack)
   - 💬 Social (synthetic)

**Success Criteria:**
✅ All 4 types visible  
✅ Each has correct badge color  
✅ Filter pills work for each type  
✅ Export includes all types  

---

### Scenario 4: Cache Performance
1. Search "quantum computing" (first time)
   - Backend logs: `[API CALL]`
2. Search "quantum computing" (second time)
   - Backend logs: `[CACHE HIT]`
3. No duplicate API calls

**Success Criteria:**
✅ First search hits API  
✅ Second search uses cache  
✅ Same results returned  
✅ No rate limit impact  

---

## 📚 Code Reference

### Backend Files
- **`backend/tools.py`** - MediaStack API client & caching
- **`backend/database.py`** - SQLite cache storage
- **`backend/main.py`** - API endpoints (`/api/signals`, `/api/search`)

### Frontend Files
- **`frontend/src/components/ApiStatus.jsx`** - Status indicator dropdown
- **`frontend/src/components/SignalCard.jsx`** - News card display
- **`frontend/src/components/FilterPills.jsx`** - Category filters
- **`frontend/src/components/TopBar.jsx`** - Top navigation with status

---

## 🚀 Going to Production

### Before Deploying:
1. **Add API key** to production environment variables
2. **Monitor usage** on MediaStack dashboard
3. **Set up cache expiration** (currently infinite)
4. **Consider paid tier** for >500 requests/month
5. **Add rate limiting** if multiple users

### Environment Variables:
```env
# Production
MEDIASTACK_API_KEY=your_production_api_key

# Staging
MEDIASTACK_API_KEY=your_staging_api_key

# Development
MEDIASTACK_API_KEY=your_dev_api_key
```

---

## ✅ Success Checklist

- [ ] Backend server running on port 8000
- [ ] Frontend server running on port 3000
- [ ] MediaStack API key configured in `.env`
- [ ] Backend logs show `[MediaStack] Successfully fetched X articles`
- [ ] API Status dropdown shows "Live" for MediaStack
- [ ] News signals appear with real article data
- [ ] External links open actual news articles
- [ ] Filter by "News" category works
- [ ] Export includes news signals
- [ ] Cache reduces API calls on repeated searches

---

**🎉 MediaStack is fully integrated and ready to use!**

For support, check:
- MediaStack Dashboard: https://mediastack.com/dashboard
- Backend logs: Terminal running `python main.py`
- Frontend console: Browser DevTools → Console tab
