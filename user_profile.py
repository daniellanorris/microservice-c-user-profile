from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os

app = FastAPI()

DATA_FILE = "profiles.json"

# JSON storage helpers
def load_profiles():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_profiles(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# Pydantic validation - rejects invalid inputs w/ 422 error before code runs
class Profile(BaseModel):
    name: str
    id: str

    # Can add additional fields later if we want

# Create profile (POST /profiles)
@app.post("/profiles")
def create_profile(profile: Profile):
    profiles = load_profiles()

    if profile.id in profiles:
        raise HTTPException(status_code=400, detail="Profile already exists")

    profiles[profile.id] = profile.model_dump()
    save_profiles(profiles)

    return {"status": "crated", "profile": profile}

# Retrieve profile (GET /profiles/{id}
@app.get("/profiles/{id}")
def read_profile(id: str):
    profiles = load_profiles()

    if id not in profiles:
        raise HTTPException(status_code=404, detail="Profile not found")

    return profiles[id]

# Update profile (PUT /profiles/{id}
@app.put("/profiles/{id}")
def update_profile(id: str, fields: dict):
    profiles = load_profiles()

    if id not in profiles:
        raise HTTPException(status_code=404, detail="Profile not found")

    profiles[id].update(fields)
    save_profiles(profiles)

    return {"status": "updated", "profile": profiles[id]}