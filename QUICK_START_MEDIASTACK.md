# MediaStack API - Quick Start Guide 🚀

## Your System is Ready! ✅

Both servers are running:
- **Backend:** http://localhost:8000 ✅
- **Frontend:** http://localhost:3000 ✅

---

## 🎯 Where to See MediaStack in Action

### 1. Open Your Browser
```
http://localhost:3000
```

### 2. Look for News Signals
Scroll down the main feed and look for cards with:
- **📰 NEWS** badge (orange color)
- **"MediaStack · [Source]"** in the header
- News article headlines and summaries

### 3. Check API Status
**Top-right corner:**
- Click the **"API Status"** button (wifi icon)
- You'll see:
  - MediaStack News: **Demo** 🟠 (because API key not yet added)
  - arXiv Papers: **Live** 🟢
  - USPTO Patents: **Live** 🟢

### 4. Filter by News
**Below the search bar:**
- Click the **"News"** filter pill
- View shows ONLY news signals
- See count badge (e.g., "News 1")

---

## 🔑 To Activate LIVE News (Optional)

### Step 1: Get Your Free API Key
1. Visit: **https://mediastack.com/product**
2. Click "Get Free API Key"
3. Sign up (no credit card needed)
4. Copy your API access key

### Step 2: Add API Key
1. Open file: `backend/.env`
2. Find this line:
   ```env
   MEDIASTACK_API_KEY=your_mediastack_api_key_here
   ```
3. Replace with your real key:
   ```env
   MEDIASTACK_API_KEY=abc123yourrealkeyhere
   ```
4. Save the file

### Step 3: Restart Backend
The backend needs to reload to pick up the new key:

**Option A: If you can see the backend terminal**
- Press `Ctrl + C` to stop
- Run: `python main.py`

**Option B: From Kiro**
- Backend will auto-reload, or manually restart from terminals panel

### Step 4: Verify It's Live
1. Refresh http://localhost:3000
2. Click **"API Status"** button
3. Should now show: MediaStack News: **Live** 🟢
4. Search for "artificial intelligence"
5. News signals will show **real articles** from actual news sources

---

## 🧪 Test It Right Now (Demo Mode)

Even without an API key, you can test the full system:

### Test 1: See News Signals
```
1. Go to http://localhost:3000
2. Default search: "solid-state batteries"
3. Scroll down - see 📰 NEWS card
4. Click external link icon (↗) - opens demo URL
```

### Test 2: Check API Status
```
1. Top-right: Click "API Status" button
2. See dropdown with all API statuses
3. MediaStack shows "Demo" with orange badge
4. See helpful message about getting API key
```

### Test 3: Filter News Only
```
1. Look for filter pills: All | Patents | Papers | News | Social
2. Click "News"
3. Only news signals remain visible
4. Badge shows count (e.g., "1")
```

### Test 4: Expand AI Reasoning
```
1. On any news signal card
2. Click "▶ WHY THIS MATTERS (AI REASONING TRACE)"
3. See detailed AI analysis of news relevance
```

### Test 5: Export News Digest
```
1. Top-right: Click "Export Digest"
2. Select "News" category
3. Choose format: JSON or TXT
4. Click Export
5. Downloads file with news signals
```

---

## 📊 Backend Logs to Watch

### Demo Mode (No API Key)
When you search, backend terminal shows:
```
[API CALL] fetch_news_mediastack for query: 'quantum computing'
[WARNING] MediaStack API key not configured. Using fallback demo data.
[INFO] Get your free API key at: https://mediastack.com/product
[INFO] Add it to backend/.env file: MEDIASTACK_API_KEY=your_key
```

### Live Mode (With API Key)
When you search, backend terminal shows:
```
[API CALL] fetch_news_mediastack for query: 'quantum computing'
[MediaStack] Requesting news for: quantum computing
[MediaStack] Successfully fetched 5 articles
```

### Cache Hit (Second Search)
When you search the same term again:
```
[CACHE HIT] fetch_news_mediastack for query: 'quantum computing'
```
(No API call made - instant result!)

---

## 🎨 What You'll See in the UI

### News Signal Card Components

**Card Header:**
```
📰 NEWS
MediaStack · TechCrunch  •  2h ago  ✓ REVIEWED (if clicked)
```

**Headline:**
```
Major R&D Consortium Announces $120M Benchmark
```

**Summary:**
```
Industry leaders accelerate commercial pilot lines.
Internal roadmap analysis indicates target mass...
```

**AI Reasoning (Expandable):**
```
▶ WHY THIS MATTERS (AI REASONING TRACE)
───────────────────────────────────────
High market momentum detected via live MediaStack
news feed. Commercial pilot construction accelerates...
```

**Tags:**
```
#MediaStack  #Market Trends  #R&D Consortium
```

**Metrics:**
```
CONFIDENCE ████████░░ 78%
```

**Actions:**
```
[↗ External Link]  [✓ Review]  [✕ Dismiss]
```

---

## 🔍 Search Terms to Try

### Technology Domains
- "artificial intelligence"
- "quantum computing"
- "solid-state batteries"
- "blockchain"
- "machine learning"
- "cryptocurrency"
- "5G networks"
- "autonomous vehicles"

### Expected Results
Each search returns:
- ~2 Papers from arXiv
- ~2 Patents from USPTO
- ~1 News article from MediaStack
- ~1 Social signal (synthetic)

---

## 🎯 Visual Indicators Reference

### Badge Colors
- 📰 **NEWS** - Orange badge
- 📄 **PAPER** - Cyan badge
- ⚖️ **PATENT** - Purple badge
- 💬 **SOCIAL** - Blue badge

### API Status Colors
- 🟢 **Live** - Green (API key working)
- 🟠 **Demo** - Orange (No API key, using fallback)
- 🔴 **Error** - Red (API connection failed)

### Urgency Indicators
- **Amber dot** on timeline - High priority signal
- **Is Urgent** badge - Requires immediate attention
- **High confidence** (>80%) - Reliable signal

---

## ⚡ Quick Commands

### Start Both Servers
```powershell
# Terminal 1 - Backend
cd backend
python main.py

# Terminal 2 - Frontend  
cd frontend
npm run dev
```

### Check Backend Health
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/health"
```

### Get News Signals
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/signals?query=blockchain&category=news" | ConvertTo-Json -Depth 5
```

### Clear Cache (If Needed)
```powershell
cd backend
Remove-Item whitespace_finder.db
python main.py
```

---

## 🎉 You're All Set!

### Current Status
✅ Backend running and healthy  
✅ Frontend displaying correctly  
✅ MediaStack integrated (Demo mode)  
✅ News signals visible  
✅ API status indicator working  
✅ All features functional  

### Optional Next Step
🔑 Add your MediaStack API key to get **real-time live news** instead of demo data

### Need Help?
- **Setup Guide:** `MEDIASTACK_SETUP.md`
- **Testing Guide:** `MEDIASTACK_TESTING.md`
- **Full Details:** `IMPLEMENTATION_COMPLETE.md`

---

**Happy researching with VIGILIX! 🚀**
