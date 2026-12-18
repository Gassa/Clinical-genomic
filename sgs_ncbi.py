"""
sgs_ncbi.py — SenGenoScope
Polite access to NCBI E-utilities (PubMed, ClinVar, Gene…).

NCBI allows 3 requests per second without an API key (10 with one). The AI agents run
several searches in parallel, which went over that limit: NCBI then answered with
"API rate limit exceeded" and every search looked empty.

This module wraps requests so that every call to eutils.ncbi.nlm.nih.gov:
  - is spaced out (shared lock across threads),
  - carries the NCBI_API_KEY from the environment when set (Render → Environment),
  - is retried with a short wait when NCBI answers 429 / rate limit.
Free key: https://account.ncbi.nlm.nih.gov/settings/ → "API Key Management".
"""
import os
import time
import threading
import logging

import requests

_NCBI_HOST = "eutils.ncbi.nlm.nih.gov"
_lock = threading.Lock()
_last = [0.0]


def _interval():
    return 0.11 if os.environ.get("NCBI_API_KEY") else 0.35


def _rate_limited(resp):
    if resp.status_code == 429:
        return True
    try:
        if "json" in (resp.headers.get("content-type") or "") and "rate limit" in str(resp.json().get("error", "")).lower():
            return True
    except Exception:
        pass
    return False


def install():
    if getattr(requests.Session.request, "_sgs_ncbi", False):
        return
    orig = requests.Session.request

    def request(self, method, url, *args, **kwargs):
        if _NCBI_HOST not in str(url):
            return orig(self, method, url, *args, **kwargs)
        params = dict(kwargs.get("params") or {})
        key = os.environ.get("NCBI_API_KEY")
        if key and "api_key" not in params:
            params["api_key"] = key
        params.setdefault("tool", "SenGenoScope")
        kwargs["params"] = params
        resp = None
        for attempt in range(4):
            with _lock:
                wait = _last[0] + _interval() - time.monotonic()
                if wait > 0:
                    time.sleep(wait)
                _last[0] = time.monotonic()
            resp = orig(self, method, url, *args, **kwargs)
            if not _rate_limited(resp):
                return resp
            logging.warning("[ncbi] rate limited, retrying")
            time.sleep(0.6 * (attempt + 1))
        return resp

    request._sgs_ncbi = True
    requests.Session.request = request
