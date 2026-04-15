import json

# Using json.load() with a file
try:
    with open('data.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
        print(f"Name: {data['name']}")
        print(f"Age: {data['price']}")
        print(f"City: {data['test type']}")

except FileNotFoundError:
    print("File not found!")
except json.JSONDecodeError:
    print("Invalid JSON format!")