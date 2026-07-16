# utils.py - API communication wrappers for the Streamlit frontend

import os
import requests
from typing import Any, Dict, List, Optional

# Read backend URL from environment variable (set this on Streamlit Cloud)
# Falls back to localhost for local development
API_BASE = os.environ.get("BACKEND_URL", "http://localhost:8000")


# ------------------------------------------------------------------
# HTTP helper utilities
# ------------------------------------------------------------------

def _get(endpoint: str, params: Optional[Dict] = None) -> Any:
    """Perform a GET request and return parsed JSON or an error dict."""
    try:
        resp = requests.get(f"{API_BASE}{endpoint}", params=params, timeout=5)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as exc:
        return {"error": str(exc)}


def _post(endpoint: str, payload: Dict) -> Any:
    """Perform a POST request and return parsed JSON or an error dict."""
    try:
        resp = requests.post(f"{API_BASE}{endpoint}", json=payload, timeout=5)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as exc:
        return {"error": str(exc)}


def _put(endpoint: str, payload: Dict) -> Any:
    """Perform a PUT request and return parsed JSON or an error dict."""
    try:
        resp = requests.put(f"{API_BASE}{endpoint}", json=payload, timeout=5)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as exc:
        return {"error": str(exc)}


def _patch(endpoint: str) -> Any:
    """Perform a PATCH request and return parsed JSON or an error dict."""
    try:
        resp = requests.patch(f"{API_BASE}{endpoint}", timeout=5)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as exc:
        return {"error": str(exc)}


def _delete(endpoint: str) -> bool:
    """Perform a DELETE request and return True if successful, False otherwise."""
    try:
        resp = requests.delete(f"{API_BASE}{endpoint}", timeout=5)
        return resp.status_code in (200, 204)
    except requests.RequestException:
        return False


# ------------------------------------------------------------------
# Task API wrappers
# ------------------------------------------------------------------

def fetch_tasks(status: Optional[str] = None, search: Optional[str] = None) -> List[Dict]:
    """Fetch tasks from the backend, optionally filtered by status or search keyword."""
    params = {}
    if status and status != "All":
        params["status"] = status
    if search:
        params["search"] = search
    result = _get("/tasks", params=params)
    return result if isinstance(result, list) else []


def create_task(title: str, description: str = "") -> Dict:
    """Send request to create a task."""
    return _post("/tasks", {
        "title": title,
        "description": description
    })


def update_task(task_id: int, title: Optional[str] = None, 
                description: Optional[str] = None, status: Optional[str] = None) -> Dict:
    """Send request to update one or more task fields."""
    payload = {}
    if title is not None:
        payload["title"] = title
    if description is not None:
        payload["description"] = description
    if status is not None:
        payload["status"] = status
    return _put(f"/tasks/{task_id}", payload)


def complete_task(task_id: int) -> Dict:
    """Mark a task as completed."""
    return _patch(f"/tasks/{task_id}/complete")


def delete_task(task_id: int) -> bool:
    """Delete a task."""
    return _delete(f"/tasks/{task_id}")


# ------------------------------------------------------------------
# History API wrappers
# ------------------------------------------------------------------

def fetch_history() -> List[Dict]:
    """Fetch the full task history log."""
    result = _get("/history")
    return result if isinstance(result, list) else []


# ------------------------------------------------------------------
# UI Display utilities
# ------------------------------------------------------------------

def format_timestamp(ts: Optional[str]) -> str:
    """Format an ISO format timestamp string into a human readable format."""
    if not ts:
        return "—"
    try:
        from datetime import datetime
        # Parse ISO timestamp, handling potential Z suffix or milliseconds
        fixed_ts = ts.replace("Z", "+00:00")
        dt = datetime.fromisoformat(fixed_ts)
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        return ts
