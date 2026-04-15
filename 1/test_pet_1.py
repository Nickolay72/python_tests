import requests as rq
import pytest

# def test_create_new_pet():
#     payload = {
#       "name": "barabas33",
#       "photoUrls": [
#         "string",
#         "string"
#       ],
#       "id": 334,
#       "category": {
#         "id": 1,
#         "name": "Dogs"
#       }
#     }
#     response = rq.post('https://petstore3.swagger.io/api/v3/pet', json = payload ).json()
#     print(response)
#     print("XXXXXX")

def new_dev():
    payload = {
        "name": "Apple bad",
        "date": {
            "year": 2025,
            "price": 1999.99,
            "CPU model": i11,
            "HD size": "1,5 TB"
        }
    }
    response = rq.post('https://api.restful-api.dev/objects', json = payload ).json()
    print(response, flush = True)