import os
import datetime as dt
from typing import List, Dict, Any, Optional
import requests

BASE = "https://www.koreaexim.go.kr/site/program/financial/exchangeJSON"


def _to_yyyymmdd(s: Optional[str]) -> str:
    if not s:
        # KST today
        kst = dt.timezone(dt.timedelta(hours=9))
        return dt.datetime.now(tz=kst).strftime("%Y%m%d")
    s = s.strip()
    if len(s) == 10 and s[4] == '-' and s[7] == '-':
        return s.replace("-", "")
    if len(s) == 8 and s.isdigit():
        return s
    raise ValueError("date must be YYYY-MM-DD or YYYYMMDD")


def build_url(api_key: str, date: Optional[str] = None, table: str = "AP01") -> str:
    ymd = _to_yyyymmdd(date)
    return f"{BASE}?authkey={api_key}&searchdate={ymd}&data={table}"


def fetch_rates(api_key: Optional[str] = None, date: Optional[str] = None, table: str = "AP01", timeout: float = 15.0) -> List[Dict[str, Any]]:
    key = api_key or os.getenv("KOREAEXIM_API_KEY")
    if not key:
        raise RuntimeError("KOREAEXIM_API_KEY not set and no api_key provided")
    url = build_url(key, date=date, table=table)
    resp = requests.get(url, timeout=timeout)
    resp.raise_for_status()
    data = resp.json()
    # API returns [] on no business day; may return error object as dict
    if isinstance(data, dict) and data.get('result') == -1:
        # error format: {"result":-1, "msg":"..."}
        raise RuntimeError(f"API error: {data.get('msg')}")
    if not isinstance(data, list):
        raise RuntimeError("Unexpected response format from Eximbank API")
    return data
