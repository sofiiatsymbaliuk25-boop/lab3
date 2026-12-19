"""Unit tests: the app in-process, no database, no partner, no network."""
import pytest
import requests

import app as shop


@pytest.fixture
def client(tmp_path, monkeypatch):
    # file-backed counter in a temp folder, never Postgres
    monkeypatch.setattr(shop, "DATABASE_URL", None)
    monkeypatch.setattr(shop, "COUNTER_FILE", tmp_path / "visits.txt")
    shop.app.config["TESTING"] = True
    return shop.app.test_client()


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.text.strip() == "ok"


def test_ready_with_file_store(client):
    r = client.get("/ready")
    assert r.status_code == 200
    assert r.get_json()["ready"] is True


def test_visits_counts_up(client):
    first = client.get("/visits").get_json()["visits"]
    second = client.get("/visits").get_json()["visits"]
    assert (first, second) == (1, 2)


def test_unknown_route_is_404(client):
    assert client.get("/nope").status_code == 404


def test_price_when_partner_answers(client, monkeypatch):
    class FakeResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {"price": "1234.56", "currency": "UAH"}

    monkeypatch.setattr(shop.requests, "get", lambda url, timeout: FakeResponse())
    body = client.get("/price/MK-II").get_json()
    assert body["price"] == "1234.56"
    assert body["currency"] == "UAH"


def test_price_when_partner_is_down(client, monkeypatch):
    def refuse(url, timeout):
        raise requests.ConnectionError("partner unreachable")

    monkeypatch.setattr(shop.requests, "get", refuse)
    r = client.get("/price/MK-II")
    assert r.status_code == 502
    assert r.get_json()["error"] == "ConnectionError"