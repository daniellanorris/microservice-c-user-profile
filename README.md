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

