import os
import time

import requests

BASE = os.environ.get("QA_BASE_URL", "http://localhost:8080")
PARTNER = os.environ.get("QA_PROFILE", "") == "partner"


def test_ready_says_postgres():
    body = requests.get(f"{BASE}/ready", timeout=5).json()
    assert body["ready"] is True
    assert body["store"] == "postgres"


def test_visits_are_counted_in_postgres():
    body = requests.get(f"{BASE}/visits", timeout=5).json()
    assert body["store"] == "postgres"
    assert body["visits"] >= 1


def test_wrong_method_is_rejected():
    r = requests.post(f"{BASE}/health", timeout=5)
    assert r.status_code == 405


def test_price_fails_fast_and_says_why_or_returns_the_stub():
    started = time.monotonic()
    r = requests.get(f"{BASE}/price/MK-II", timeout=10)
    elapsed = time.monotonic() - started
    body = r.json()
    if PARTNER:
        assert (body["price"], body["currency"]) == ("1234.56", "UAH")
    else:
        assert r.status_code == 502
        assert body["error"]
        assert body["source"].endswith("/v1/catalog/MK-II")
        assert elapsed < 5