"""
Topic 2: None
Run: python 02_none.py
"""

# None represents the absence of a value.
# It is similar to null in JavaScript.

username = None

if username is None:
    print("No username has been provided")
else:
    print(f"Welcome, {username}")

# A function can return None when it has no return statement.
def print_status():
    print("Checking test status")

result = print_status()
print("Function result:", result)


