from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator, ConfigDict
from typing import Optional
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

    # 10 optional fields
    # Can change field names to be descriptive of what the field is if we want, maybe
    # two fields per main program + some possible overlap, i.e. each main program will
    # likely have a username field
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None
    field_5: Optional[str] = None
    field_6: Optional[str] = None
    field_7: Optional[str] = None
    field_8: Optional[str] = None
    field_9: Optional[str] = None
    field_10: Optional[str] = None

    # Validates name and id, blocks empty strings
    @field_validator("name", "id")
    @classmethod
    def not_empty(cls, value, info):
        if not value.strip():
            raise ValueError(f"{info.field_name} cannot be empty")

        return value

# PUT requests - fields that are allowed to be updated after a profile is created. id is excluded because it is the lookup key for the profile
class ProfileUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid") # rejects unknown keys

    name: Optional[str] = None # allows the user to update their name after profile creation, because people change their name sometimes
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None
    field_5: Optional[str] = None
    field_6: Optional[str] = None
    field_7: Optional[str] = None
    field_8: Optional[str] = None
    field_9: Optional[str] = None
    field_10: Optional[str] = None

    # Blocks empty name field. Only runs if changes were made to the name field so that a PUT is not rejected if no changes were made to the name field
    @field_validator("name")
    @classmethod
    def validate_name_if_set(cls, value):
        if value is not None and not value.strip():
            raise ValueError("name cannot be empty")

        return value

# Create profile (POST /profiles)
@app.post("/profiles")
def create_profile(profile: Profile):
    profiles = load_profiles()

    if profile.id in profiles:
        raise HTTPException(status_code=400, detail="Profile already exists")

    profiles[profile.id] = profile.model_dump()
    save_profiles(profiles)

    return {"status": "created", "profile": profile}

# Retrieve profile (GET /profiles/{id})
@app.get("/profiles/{id}")
def read_profile(id: str):
    profiles = load_profiles()

    if id not in profiles:
        raise HTTPException(status_code=404, detail="Profile not found")

    # Always pulls name and id, only pulls optional fields if they're populated
    profile = profiles[id]
    populated_profile ={
        key: value for key, value in profile.items()
        if key in ("name", "id") or value is not None
    }

    return populated_profile

# Update profile (PUT /profiles/{id})
@app.put("/profiles/{id}")
def update_profile(id: str, fields: ProfileUpdate):
    profiles = load_profiles()

    if id not in profiles:
        raise HTTPException(status_code=404, detail="Profile not found")

    updates = fields.model_dump(exclude_unset=True) # only includes fields not defaulted to None
    profiles[id].update(updates)
    save_profiles(profiles)

    return {"status": "updated", "profile": profiles[id]}

# Delete profile (DELETE /profiles/{id})
@app.delete("/profiles/{id}")
def delete_profile(id: str):
    profiles = load_profiles()

    if id not in profiles:
        raise HTTPException(status_code=404, detail="Profile not found")

    deleted_profile = profiles.pop(id)
    save_profiles(profiles)

    return {"status": "deleted", "profile": deleted_profile}