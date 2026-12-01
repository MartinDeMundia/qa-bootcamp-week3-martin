"""
Topic 5: Conditionals - if, elif and else
Run: python 05_conditionals.py
"""

status_code = 404

if status_code == 200:
    print("Request successful")
elif status_code == 404:
    print("Resource not found")
elif status_code == 500:
    print("Server error")
else:
    print("Unexpected status code")

