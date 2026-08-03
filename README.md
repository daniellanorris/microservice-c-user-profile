Overview:

The User Profile microservice provides a simple REST API for creating, retrieving, and updating user profiles. Each profile contains a required "name" and "ID".
This microservice is designed to support multiple main programs by storing user-specific data in a shared, centralized service. 
Profiles are stored in a JSON file (profiles.json) for easy portability and testing.

How to REQUEST data from the User Profile microservice:
1. Create a profile
   
   POST /profiles

   REQUIRED fields:
   
   - name
   
   - ID

   OPTIONAL fields:
   
   - Any relevant program-specific fields


   Example Python request:

    import requests

    profile = {
        "name": "Alejandro",
        "id": "user123",
        "favorite_mushroom": "Morel"
    }

    response = requests.post("http://127.0.0.1:8000/profiles", json=profile)
   
    print(response.json())


2. Retrieve a profile


   GET /profiles/{ID}

   Example Python request:
   
   import requests

   response = requests.get("http://127.0.0.1:8000/profiles/user123")
   
   print(response.json())


3. Update a profile

   PUT /profiles/{ID}

   Example Python request:

   import requests

   updated_fields = {
      "favorite_mushroom": "Chanterelle",
      "experience_level": "Intermediate"
   }

   response = requests.put("http://127.0.0.1:8000/profiles/user123", json=updated_fields)
   
   print(response.json())


How to RECEIVE data from the User Profile microservice:

All data is returned from the service as JSON objects. Your program can parse these objects to display or use the data.

Example request:

import requests

response = requests.get("http://127.0.0.1:8000/profiles/user123")

if response.status_code == 200:

    profile = response.json()
    
    print("Name:", profile["name"])
    
    print("ID:", profile["id"])
    
    print("Fields:", profile)
    
else:
    print("Error:", response.json())

Example JSON response:

{
    "name": "Al",
    "id": "user123",
    "favorite_mushroom": "Chanterelle",
    "experience_level": "Intermediate"
}

Error Responses:
400: creating a profile with an ID that exists already
404: requesting, updating, deleting a nonexistent ID
422: validation failure such as an empty name or ID field, or a PUT request with invalid fields

for any error, the response is a JSON object with a detail key that describes what went wrong. example: {error: profile not found}

UML Sequence Diagram:
```
Main Program                    User Profile Microservice
          |                                     |
          |---------------- POST /profiles ---------------->|
          |        {name, id, field_1...field_10}            |
          |<--------------- 200 OK (created) ----------------|
                Error: 400 if id exists, 422 if name/id missing
          |                                     |
          |-------------- GET /profiles/id --------------->|
          |<--------------- 200 OK (profile) ---------------|
                Error: 404 if id not found
          |                                     |
          |-------------- PUT /profiles/id --------------->|
          |        {fields to update}                        |
          |<--------------- 200 OK (updated) ---------------|
                Error: 404 if id not found, 422 if invalid field
          |                                     |
          |------------- DELETE /profiles/id ------------->|
          |<--------------- 200 OK (deleted) ---------------|
                Error: 404 if id not found
```
