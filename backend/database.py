import sqlite3
import json
import os
from typing import Optional, Dict, Any

DB_PATH = os.path.join(os.path.dirname(__file__), "whitespace_finder.db")

def init_db():
    """Initialize SQLite database tables for caching raw API calls and agent analyses."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Table for caching raw API responses (arXiv, PatentsView)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS api_cache (
            query_key TEXT PRIMARY KEY,
            source TEXT NOT NULL,
            data_json TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Table for caching final agent analysis results
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analysis_cache (
            domain_query TEXT PRIMARY KEY,
            result_json TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()

def get_api_cache(query_key: str, source: str) -> Optional[list]:
    """Retrieve cached API response for a given query key and source."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT data_json FROM api_cache WHERE query_key = ? AND source = ?",
        (query_key.lower().strip(), source)
    )
    row = cursor.fetchone()
    conn.close()
    if row:
        try:
            return json.loads(row[0])
        except Exception:
            return None
    return None

def set_api_cache(query_key: str, source: str, data: list):
    """Save API response into cache."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR REPLACE INTO api_cache (query_key, source, data_json) VALUES (?, ?, ?)",
        (query_key.lower().strip(), source, json.dumps(data))
    )
    conn.commit()
    conn.close()

def get_analysis_cache(domain_query: str) -> Optional[Dict[str, Any]]:
    """Retrieve cached final analysis for a domain."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT result_json FROM analysis_cache WHERE domain_query = ?",
        (domain_query.lower().strip(),)
    )
    row = cursor.fetchone()
    conn.close()
    if row:
        try:
            return json.loads(row[0])
        except Exception:
            return None
    return None

def set_analysis_cache(domain_query: str, result: Dict[str, Any]):
    """Save final analysis into cache."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR REPLACE INTO analysis_cache (domain_query, result_json) VALUES (?, ?)",
        (domain_query.lower().strip(), json.dumps(result))
    )
    conn.commit()
    conn.close()

def get_recent_analyses(limit: int = 10) -> list:
    """Get recent cached analyses for quick history display."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT domain_query, result_json, created_at FROM analysis_cache ORDER BY created_at DESC LIMIT ?",
        (limit,)
    )
    rows = cursor.fetchall()
    conn.close()
    results = []
    for r in rows:
        try:
            parsed = json.loads(r[1])
            results.append({
                "domain": r[0],
                "result": parsed,
                "created_at": r[2]
            })
        except Exception:
            continue
    return results

# Initialize DB on module import
init_db()
