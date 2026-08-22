# MediaStack API Integration Guide 📰

## Overview
VIGILIX uses the **MediaStack API** to fetch live global tech news and media articles related to your research domain. This provides real-time market intelligence alongside academic papers and patent data.

---

## 🔑 Getting Your MediaStack API Key

### Step 1: Sign Up
1. Visit: **https://mediastack.com/product**
2. Click "Get Free API Key" or "Sign Up"
3. Create a free account (no credit card required)

### Step 2: Get Your API Key
1. After signing up, go to your dashboard
2. Copy your API access key from the dashboard
3. Free tier includes:
   - ✅ 500 requests/month
   - ✅ Live news data
   - ✅ Global sources
   - ✅ HTTP support

---

## 🛠️ Installation & Configuration

### 1. Add Your API Key
Open the file: `backend/.env`

Replace this line:
```env
MEDIASTACK_API_KEY=your_mediastack_api_key_here
```

With your actual API key:
```env
MEDIASTACK_API_KEY=abc123def456ghi789  # Your real key here
```

### 2. Restart the Backend Server
After adding your API key, restart the backend:

```powershell
# Stop the current backend (Ctrl+C in the terminal)
# Then restart:
cd backend
python main.py
```

---

## 📡 How MediaStack Works in VIGILIX

### API Endpoint Used
```
http://api.mediastack.com/v1/news
```

### What It Fetches
When you search for a domain (e.g., "solid-state batteries"), VIGILIX:

1. **Queries MediaStack** with your keywords
2. **Filters** for English language articles
3. **Caches** results in SQLite database
4. **Displays** as "news" type signals in the UI

### Example Request
```python
params = {
    "access_key": "your_api_key",
    "keywords": "solid-state batteries",
    "languages": "en",
    "limit": 5
}
```

### Response Format
```json
{
  "title": "Major R&D Consortium Announces Breakthrough",
  "summary": "Industry leaders accelerate pilot lines...",
  "source": "TechCrunch",
  "url": "https://techcrunch.com/article",
  "published_date": "2026-08-22"
}
```

---

## 🧪 Testing MediaStack Integration

### Option 1: Via Frontend UI
1. Open: http://localhost:3000
2. Search for any tech domain (e.g., "quantum computing")
3. Look for signals with type "news" and source "MediaStack"

### Option 2: Via API Direct
```powershell
# Test the API endpoint directly
Invoke-RestMethod -Uri "http://localhost:8000/api/signals?query=artificial+intelligence&category=news" -Method GET | ConvertTo-Json -Depth 5
```

### Option 3: Check Logs
Watch backend terminal for:
```
[API CALL] fetch_news_mediastack for query: 'your-search-term'
```

Or if cached:
```
[CACHE HIT] fetch_news_mediastack for query: 'your-search-term'
```

---

## 🎯 Where News Signals Appear

MediaStack news will appear in your VIGILIX dashboard as:

### Signal Card
```
📰 NEWS
MediaStack · TechCrunch
"Major R&D Consortium Announces $120M Benchmark"

Confidence: 78% | Urgency: 68% | Novelty: 75%
```

### Filter Options
- Filter by "News" category in the signal timeline
- Export news-only feeds via the export modal
- View news signals in the right panel details

---

## 🔄 Fallback Behavior

### Without API Key
If `MEDIASTACK_API_KEY` is empty or invalid, VIGILIX:
- ✅ Still works (no errors)
- ✅ Uses synthetic fallback news data
- ✅ Displays demo news signals
- ℹ️ Shows placeholder data for testing

### With API Key
- ✅ Fetches real-time global news
- ✅ Shows actual published articles
- ✅ Provides live market intelligence
- ✅ Caches to avoid rate limits

---

## 📊 Code Location

All MediaStack integration code is in:
```
backend/tools.py
```

### Key Function
```python
def fetch_news_mediastack(query: str, limit: int = 5) -> List[Dict[str, Any]]:
    """
    Fetch live global tech news from MediaStack API.
    Checks SQLite cache first to avoid rate limits.
    """
```

### Used By
- `/api/signals` - Main signal feed endpoint
- `generate_signals_for_domain()` - Unified signal aggregator
- Cache system - SQLite storage with "mediastack" source type

---

## 🚀 Benefits of MediaStack Integration

✅ **Real-Time Market Intelligence**
- Track competitor announcements
- Monitor industry trends
- Identify commercialization signals

✅ **Patent Strategy Insights**
- News about R&D investments
- Product launch announcements
- Funding rounds in your tech domain

✅ **Comprehensive Research**
- Combines with arXiv papers
- Cross-references with USPTO patents
- Creates complete competitive landscape

---

## 🔧 Troubleshooting

### Issue: No News Results
**Solution:** Check that:
1. API key is correctly set in `backend/.env`
2. Backend server was restarted after adding key
3. Your search query is in English
4. You haven't exceeded free tier limit (500/month)

### Issue: "Invalid API Key" Error
**Solution:**
1. Verify key is copied correctly (no extra spaces)
2. Check if key is active in MediaStack dashboard
3. Ensure you're using HTTP (not HTTPS) in free tier

### Issue: Rate Limit Exceeded
**Solution:**
- VIGILIX caches all results in SQLite
- Cached queries won't hit the API again
- Clear cache only when needed
- Consider upgrading MediaStack plan for higher limits

---

## 📈 Upgrade Options

MediaStack offers paid plans for higher usage:

| Plan | Requests/Month | Price |
|------|---------------|-------|
| Free | 500 | $0 |
| Basic | 50,000 | $9.99/mo |
| Professional | 500,000 | $49.99/mo |
| Business | 2,500,000 | $199.99/mo |

All plans include HTTPS support and historical data access.

---

## 🎓 Further Reading

- **MediaStack Documentation:** https://mediastack.com/documentation
- **API Reference:** https://mediastack.com/documentation#news
- **Supported Sources:** 7,500+ global news sources
- **Language Support:** 50+ languages (VIGILIX filters for English)

---

## ✅ Quick Start Checklist

- [ ] Sign up at https://mediastack.com
- [ ] Copy API key from dashboard
- [ ] Add key to `backend/.env`
- [ ] Restart backend server
- [ ] Test search in VIGILIX UI
- [ ] Verify "news" signals appear
- [ ] Check backend logs for API calls

---

**Need Help?** Check the backend terminal logs for detailed error messages or MediaStack API responses.
