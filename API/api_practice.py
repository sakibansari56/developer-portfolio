import json
from urllib.request import urlopen

url = "https://jsonplaceholder.typicode.com/todos/1"

with urlopen(url) as response:
    data = json.loads(response.read().decode("utf-8"))

with open("api_response.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

print("API request successful!")
print("Todo ID:", data["id"])
print("Title:", data["title"])
print("Completed:", data["completed"])