from fastapi.testclient import TestClient

from app import app
from jobfeed.feed import load, search, min_years

client = TestClient(app)


def test_search_defaults_are_fresher_only_and_newest_first():
    out = search(load())
    assert out and all(min_years(j["experience"]) <= 1 for j in out)
    dates = [j["posted_on"] for j in out]
    assert dates == sorted(dates, reverse=True)


def test_city_and_role_filter():
    out = search(load(), city="pune", role_contains="ANALYST")
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in out)


def test_alias_city_search():
    assert search(load(), city="bangalore") == search(load(), city="Bengaluru")


def test_fresher_only_false_returns_more():
    assert len(search(load(), fresher_only=False)) > len(search(load()))


def test_no_duplicates():
    out = search(load(), fresher_only=False)
    keys = [(j["company"].lower(), j["title"].lower(), j["city"]) for j in out]
    assert len(keys) == len(set(keys))


def test_endpoint():
    r = client.get("/jobs", params={"city": "Pune", "q": "analyst"})
    assert r.status_code == 200
    body = r.json()
    assert body["count"] == len(body["jobs"])
    assert all(j["city"] == "Pune" for j in body["jobs"])
    assert client.get("/jobs").status_code == 200
