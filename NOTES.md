# Notes
**What broke:** (1) `min_years` took the last number, so "0-2 yrs" and "1-3 years" counted as 2 and 3 and freshers were dropped. (2) `normalize_city` looked up aliases case-sensitively, so "Bangalore" and "PUNE" were not cleaned. (3) `dedupe` compared raw company/title/city, so "DATA ANALYST"/"pune" slipped through as a second post.
**Changed:** `min_years` uses the first (lowest) number. `normalize_city` lowercases for the alias lookup. `dedupe` compares lowercased company/title and the normalized city (url is not in the key, so utm params don't matter). Tests untouched.
**Added:** `search(jobs, city, role_contains, fresher_only=True)` in `jobfeed/feed.py` (cleans, filters, newest first) and `app.py`, a FastAPI `GET /jobs?city=Pune&q=analyst`, plus 6 extra tests in `tests/test_search_api.py`.
**Threw away:** no deployment (ran out of the time box, runs locally with `uvicorn app:app`). No pagination, no fuzzy search. I did not decide if "Remote" should match every city.
**Limits:** "fresher" = accepts 0 or 1 years; posts with no number and no "fresher" word are dropped. AI (Claude) helped write this; prompts are in the form.
