
# Three test users
user_one = {
    "id": 1,
    "username": "user_one",
    "settings": {
        "notifications": True
    }
}

user_two = {
    "id": 2,
    "username": "user_two"
}

user_three = {
    "id": 3,
    "username": "user_three",
    "settings": {
        "notifications": False
    }
}


# Safely check notification settings
def is_notified(user):
    settings = user.get("settings", {})
    return settings.get("notifications", False)


# Print results for all three users
print(is_notified(user_one))
print(is_notified(user_two))
print(is_notified(user_three))
