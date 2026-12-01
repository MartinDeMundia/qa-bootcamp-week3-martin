"""
Topic 3: Dictionaries
Run: python 03_dictionaries.py
"""

# A dictionary stores data as key-value pairs.
user = {
    "username": "Martin",
    "role": "QA Engineer",
    "active": True
}

# Access a value using its key.
print("Username:", user["username"])

# .get() safely retrieves a key that may not exist.
print("Email:", user.get("email"))
print("Email with default:", user.get("email", "Not provided"))

# Add or update a dictionary value.
user["email"] = "mugambi.m.mundia@gmail.com"
user["active"] = False
print("Updated user:", user)

