
import requests

# API endpoint
url = "https://api.practicesoftwaretesting.com/products"

# Send GET request with a 10-second timeout
response = requests.get(url, timeout=10)

# Print HTTP status code
print("Status code:", response.status_code)

# Check whether the request was successful
response.raise_for_status()

# Convert JSON response into Python dictionary
data = response.json()

# Print total number of products
print("Total products:", data.get("total"))
