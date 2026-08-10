from fastapi import FastAPI, HTTPException
import json
import os

app = FastAPI()

PROFILE_FILE = "profiles.json"


# -----------------------------
# Helpers
# -----------------------------
def load_profiles():
    """Load the profiles file, creating it if needed."""
    if not os.path.exists(PROFILE_FILE):
        with open(PROFILE_FILE, "w") as f:
            json.dump({"profiles": []}, f, indent=2)

    with open(PROFILE_FILE, "r") as f:
        data = json.load(f)

    # Guarantee correct structure
    if "profiles" not in data or not isinstance(data["profiles"], list):
        data = {"profiles": []}
        with open(PROFILE_FILE, "w") as f:
            json.dump(data, f, indent=2)

    return data


def save_profiles(data):
    """Write the profiles file safely."""
    with open(PROFILE_FILE, "w") as f:
        json.dump(data, f, indent=2)


# -----------------------------
# Routes
# -----------------------------
@app.post("/profiles")
def create_profile(profile: dict):
    """
    Create a new profile.
    Expects JSON containing:
    {
        "name": "...",
        "id": "...",
        "password_hash": "...",
        "identified_mushrooms": [...]
    }
    """
    data = load_profiles()

    user_id = profile.get("id")
    if not user_id:
        raise HTTPException(status_code=400, detail="Missing user id")

    # Check if user exists
    for p in data["profiles"]:
        if p["id"] == user_id:
            raise HTTPException(status_code=409, detail="User already exists")

    # Store full profile exactly as sent
    data["profiles"].append(profile)
    save_profiles(data)

    return profile


@app.get("/profiles/{user_id}")
def get_profile(user_id: str):
    """Retrieve a profile by ID."""
    data = load_profiles()

    for p in data["profiles"]:
        if p["id"] == user_id:
            return p

    raise HTTPException(status_code=404, detail="Profile not found")


@app.put("/profiles/{user_id}")
def update_profile(user_id: str, fields: dict):
    """
    Update fields in a profile.
    Example payload:
    {
        "identified_mushrooms": [...],
        "password_hash": "..."
    }
    """
    data = load_profiles()

    for p in data["profiles"]:
        if p["id"] == user_id:
            for key, value in fields.items():
                p[key] = value

            save_profiles(data)
            return p

    raise HTTPException(status_code=404, detail="Profile not found")
