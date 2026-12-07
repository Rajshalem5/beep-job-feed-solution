"""GET /jobs?city=Pune&q=analyst  ->  JSON list of jobs, newest first."""
from typing import Optional

from fastapi import FastAPI, Query

from jobfeed.feed import load, search

app = FastAPI(title="job-feed")
JOBS = load()


@app.get("/jobs")
def jobs(
    city: Optional[str] = None,
    q: Optional[str] = None,
    fresher_only: bool = Query(True, description="set false to include experienced roles"),
):
    result = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return {"count": len(result), "jobs": result}
