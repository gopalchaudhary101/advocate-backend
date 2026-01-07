import os
import sys

# ensure parent dir of the inner `app` package is on sys.path so uvicorn reload
# subprocesses on Windows can import `app` (minimal, safe fix)
_PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if _PROJECT_ROOT not in sys.path:
    sys.path.insert(0, _PROJECT_ROOT)

from fastapi import FastAPI
from app.database import connect_db
from app.api.v1.router import api_router

app = FastAPI(
    title="Advocate Backend API",
    version="1.0.0"
)


@app.on_event("startup")
def startup_event():
    connect_db()


app.include_router(api_router)


@app.get("/")
def root():
    return {"message": "Advocate Backend is running"}
