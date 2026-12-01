"""
Topic 4: Functions
Run: python 04_functions.py
"""

def greet(name):
    return f"Hello, {name}"

message = greet("Martin")
print(message)

def calculate_total(quantity, unit_price):
    return quantity * unit_price

total = calculate_total(3, 250)
print("Order total:", total)

