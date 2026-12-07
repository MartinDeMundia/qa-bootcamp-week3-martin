
from src.profile_validator import is_notified


# Case 1: User has notifications enabled
def test_user_one_notifications_enabled():
    user = {
        "id": 1,
        "username": "user_one",
        "settings": {"notifications": True}
    }

    assert is_notified(user) is True


# Case 2: User has no settings
def test_user_two_missing_settings():
    user = {
        "id": 2,
        "username": "user_two"
    }

    assert is_notified(user) is False


# Case 3: User has notifications disabled
def test_user_three_notifications_disabled():
    user = {
        "id": 3,
        "username": "user_three",
        "settings": {"notifications": False}
    }

    assert is_notified(user) is False


# Case 4: Settings exist but notifications are missing
def test_missing_notifications():
    user = {
        "id": 4,
        "username": "user_four",
        "settings": {}
    }

    assert is_notified(user) is False
