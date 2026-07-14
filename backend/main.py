# main.py - FastAPI application entry point

import sys
import os

# Add backend directory to path so sibling/child modules resolve correctly
sys.path.insert(0, os.path.dirname(__file__))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import init_db
from routers import task_routes, history_routes

# ------------------------------------------------------------------
# App setup
# ------------------------------------------------------------------

app = FastAPI(
    title="Todo List API",
    description="REST API for managing todo tasks with full history tracking.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_event():
    init_db()


# ------------------------------------------------------------------
# Include Routers
# ------------------------------------------------------------------

app.include_router(task_routes.router)
app.include_router(history_routes.router)


# ------------------------------------------------------------------
# Run with: uvicorn main:app --reload --port 8000
# ------------------------------------------------------------------

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
