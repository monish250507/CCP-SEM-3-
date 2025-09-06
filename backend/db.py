import json, os, hashlib
from typing import Dict, Any

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
CAREERS_PATH = os.path.join(DATA_DIR, "careers.json")
LEARNING_PATH = os.path.join(DATA_DIR, "learning.json")
USERS_PATH = os.path.join(DATA_DIR, "users.json")

# --- core loaders ---
def load_careers(path: str = CAREERS_PATH):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_learning(path: str = LEARNING_PATH):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

# --- user store (JSON) ---
def _ensure_users():
    if not os.path.exists(USERS_PATH):
        with open(USERS_PATH, "w", encoding="utf-8") as f:
            json.dump({"users": {}}, f)

def _read_users() -> Dict[str, Any]:
    _ensure_users()
    with open(USERS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def _write_users(data: Dict[str, Any]):
    with open(USERS_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def _hash(pw: str) -> str:
    return hashlib.sha256(pw.encode("utf-8")).hexdigest()

def signup(username: str, password: str) -> bool:
    store = _read_users()
    if username in store["users"]:
        return False
    store["users"][username] = {
        "password_hash": _hash(password),
        "profile": {"name": "", "education": "", "interests": ""},
        "assessment": {"scores": {}, "answers": {}},
        "progress": {"career": "", "completed": []}
    }
    _write_users(store)
    return True

def login(username: str, password: str) -> bool:
    store = _read_users()
    user = store["users"].get(username)
    return bool(user and user["password_hash"] == _hash(password))

def get_user(username: str) -> Dict[str, Any] | None:
    store = _read_users()
    return store["users"].get(username)

def save_profile(username: str, profile: Dict[str, Any]):
    store = _read_users()
    if username in store["users"]:
        store["users"][username]["profile"] = profile
        _write_users(store)

def save_assessment(username: str, scores: Dict[str, float], answers: Dict[str, Any]):
    store = _read_users()
    if username in store["users"]:
        store["users"][username]["assessment"] = {"scores": scores, "answers": answers}
        _write_users(store)

def get_assessment(username: str) -> Dict[str, Any]:
    store = _read_users()
    user = store["users"].get(username, {})
    return user.get("assessment", {"scores": {}, "answers": {}})

def save_progress(username: str, career: str | None = None, completed: list | None = None):
    store = _read_users()
    if username in store["users"]:
        prog = store["users"][username].get("progress", {"career": "", "completed": []})
        if career is not None:
            prog["career"] = career
        if completed is not None:
            prog["completed"] = completed
        store["users"][username]["progress"] = prog
        _write_users(store)

def get_progress(username: str) -> Dict[str, Any]:
    store = _read_users()
    user = store["users"].get(username, {})
    return user.get("progress", {"career": "", "completed": []})
