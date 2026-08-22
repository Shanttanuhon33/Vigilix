# VIGILIX 🔬💡

An autonomous AI research agent application that discovers "whitespace" opportunities—unpatented technology gaps between recently published academic papers (arXiv) and patent filings (PatentsView) within any technical domain.

![VIGILIX](https://img.shields.io/badge/Stack-React%20%7C%20FastAPI%20%7C%20Anthropic%20Claude%20%7C%20SQLite-6366f1)

---

## 🌟 Key Features

1. **Autonomous Tool-Calling Agent**: Powered by Anthropic Claude API tool calling to query research papers (`fetch_papers`) and patents (`fetch_patents`).
2. **Autonomous Query Refinement Loop**: Evaluates result density and automatically refines search queries up to 2 loops when initial results are insufficient.
3. **Multi-Source Data Integration**:
   - **arXiv API**: Academic preprints & published papers.
   - **PatentsView API**: Issued USPTO patents & applications.
   - **MediaStack API**: Live global tech news & media coverage.
4. **SQLite Caching Engine**: Caches raw API responses and final whitespace analyses locally for instant replay and rate limit protection.
5. **Real-time Agent Status Streaming**: Emits Server-Sent Events (SSE) to display step-by-step progress ("Searching papers...", "Searching patents...", "Cross-referencing...", "Refining search...").
6. **API Status Monitoring**: Visual dashboard indicator showing live connection status for all data sources (MediaStack, arXiv, PatentsView).
7. **Zero-Configuration Fallback Mode**: Functions automatically out-of-the-box even without API keys, allowing seamless local testing and demoing.

---

## 📁 Repository Structure

```
.
├── README.md                  # Comprehensive setup & architecture documentation
├── .env.example               # Template for environment variables
├── backend/
│   ├── main.py                # FastAPI endpoints & SSE streaming handler
│   ├── agent.py               # Anthropic Claude tool-calling agent loop
│   ├── tools.py               # arXiv & PatentsView API integrations
│   ├── database.py            # SQLite caching layer
│   ├── requirements.txt       # Python backend dependencies
│   └── .env                   # Backend environment file (API keys)
└── frontend/
    ├── package.json           # Frontend dependencies
    ├── vite.config.js         # Vite configuration & proxy rules
    ├── index.html             # Entry HTML document
    └── src/
        ├── App.jsx            # Main React layout
        ├── index.css          # Design system stylesheet
        └── components/
            ├── Header.jsx          # Header & informational modal
            ├── SearchBar.jsx       # Domain input & preset chips
            ├── AgentStatus.jsx     # Live step progress indicator
            ├── InsightCard.jsx     # Headline whitespace gap result
            ├── EvidenceColumns.jsx # Comparative papers vs patents layout
            └── HistoryDrawer.jsx   # Cached history drawer
```

---

## 🚀 How to Run

### 1. Prerequisites
- Python 3.9+
- Node.js 18+ & npm

### 2. Backend Setup
```bash
cd backend
python -m venv venv
# Windows PowerShell activation:
.\venv\Scripts\Activate.ps1
# Mac/Linux activation:
# source venv/bin/activate

pip install -r requirements.txt
```

*(Optional)* Configure API keys in `backend/.env`:
```env
# Anthropic Claude (optional - has built-in fallback)
ANTHROPIC_API_KEY=your_actual_anthropic_api_key_here

# MediaStack News API (optional - get free key at https://mediastack.com)
MEDIASTACK_API_KEY=your_actual_mediastack_api_key_here
```
> **Note**: Both API keys are optional. The system automatically uses fallback engines with real arXiv, PatentsView, and demo news data when keys are not provided.

Start the FastAPI server:
```bash
python main.py
# Server starts at http://localhost:8000
```

### 3. Frontend Setup
In a separate terminal window:
```bash
cd frontend
npm install
npm run dev
# App opens at http://localhost:3000
```

---

## 🧪 API Endpoints

- `POST /api/search`: Accepts `{ "query": "solid-state batteries" }` and returns structured JSON analysis.
- `GET /api/search/stream?query=...`: Server-Sent Events stream for step-by-step agent progress.
- `GET /api/signals?query=...&category=...`: Returns unified signal feed (papers, patents, news, social).
- `GET /api/metrics?query=...`: Returns KPI metrics and competitor pulse data.
- `GET /api/history`: Returns recent cached whitespace analyses.
- `GET /api/export?query=...&format=json|txt`: Export digest in JSON or plain text format.
- `GET /api/health`: Health status check.

---

## 📰 MediaStack Integration

VIGILIX integrates with [MediaStack](https://mediastack.com) to provide live global tech news alongside academic papers and patent data.

### Features:
- **Real-time news** from 7,500+ global sources
- **500 free requests/month** on free tier
- **Automatic caching** to avoid rate limits
- **Fallback demo data** when API key not configured
- **Visual status indicator** showing Live vs Demo mode

### Setup:
1. Get free API key: https://mediastack.com/product
2. Add to `backend/.env`: `MEDIASTACK_API_KEY=your_key`
3. Restart backend server
4. Check API Status indicator in top-right of UI

See [`MEDIASTACK_SETUP.md`](./MEDIASTACK_SETUP.md) and [`MEDIASTACK_TESTING.md`](./MEDIASTACK_TESTING.md) for detailed guides.
