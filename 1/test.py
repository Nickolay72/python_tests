import requests as rq
import pytest

def create_new_obj():
    payload = {
        "name": "barabas31",
        "photoUrls": [
            "string",
            "string"
        ],
        "id": 444,
        "category": {
            "id": 5,
            "name": "Cow"
        }
    }
    response = rq.post('https://petstore3.swagger.io/api/v3/pet', json=payload).json()
    print (response['id'], flush=True)
    return response['id']

def test_p1():
    payload = {
              "name": "barabas31",
               "photoUrls": [
                    "string",
                    "string"
                  ],
                  "id": 335,
                  "category": {
                    "id": 1,
                    "name": "Dogs"
                  }
                }
    response = rq.post('https://petstore3.swagger.io/api/v3/pet', json = payload ).json()
    print(response, flush = True)
    assert response["name"] == payload["name"]


def test_p2():
    payload = {
          "name": "barabas31",
          "photoUrls": [
            "string",
            "string"
          ],
          "id": 335,
          "category": {
            "id": 111,
            "name": "Super Dogs"
          },
          "tags": [
            {
              "id": 1971,
              "name": "string"
            },
            {
              "id": 3026,
              "name": "string"
            }
          ],
          "status": "available"
        }
    response = rq.post('https://petstore3.swagger.io/api/v3/pet', json = payload ).json()
    print(response, flush = True)
    assert response['id'] == payload['id']



def test_p3():
    payload = {
         "name": "barabas33",
          "photoUrls": [
            "string",
            "string"
          ],
          "id": 335,
          "category": {
            "id": 1,
            "name": "Doggy"
          },
          "tags": [
            {
              "id": 2026,
              "name": "Crokodil"
            },
            {
              "id": 4026,
              "name": "Turtle"
            }
          ],
          "status": "available"
        }
    response = rq.put('https://petstore3.swagger.io/api/v3/pet', json = payload ).json()
    print(response["id"], flush = True)
    print(response, flush = True)
    assert response["name"] == payload["name"]

def test_p4():
    response = rq.get('https://petstore3.swagger.io/api/v3/pet/findByStatus?status=available').json()
    print(response, flush = True)

    response = rq.delete('https://petstore3.swagger.io/api/v3/pet/{522935}')
    print(response, flush = True)
    assert response.status_code == 200

    # response = rq.post('https://api.restful-api.dev/objects', json = payload ).json()
    # print(response, flush = True)