import json 

# Gets the API key
with open("token.json", "r") as file:
    data = json.load(file)
    print(data["API_TOKEN"])