import requests as rq
import pytest
#import allure


@pytest.fixture()
def obj_id():
    payload = {
                "name": "Apple good",
                "date": {
                    "year": 2025,
                    "price": 1999.99,
                    "CPU model": 'i11',
                    "HD size": "1,5 TB"
                }
            }

    response = rq.post('https://api.restful-api.dev/objects', json = payload ).json()
    obj_id = response['id']
    print(obj_id, flush=True)
    yield obj_id
    rq.delete(f'https://api.restful-api.dev/objects/{obj_id}')

def test_create_obj():
    payload = {
                "name": "Apple good",
                "date": {
                    "year": 2026,
                    "price": 999.99,
                    "CPU model": 'i11',
                    "HD size": "2,5 TB"
                }
            }

    response = rq.post('https://api.restful-api.dev/objects', json=payload).json()
    # print(response, flush=True)
    assert response['name'] == payload['name']

def test_get_obj(obj_id):

    # obj_id = create_obj()
    print(obj_id, flush=True)
    response = rq.get(f'https://api.restful-api.dev/objects/{obj_id}').json()

    # print(response, flush=True)
    assert response["id"] == obj_id

def test_mod_obj(obj_id):
    # obj_id = create_obj()
    payload = {
                "name": "Apple good",
                "date": {
                    "year": 2025,
                    "price": 1999.99,
                    "CPU model": 'i11',
                    "HD size": "1,5 TB"
                }
            }
    response = rq.put(f'https://api.restful-api.dev/objects/{obj_id}', json = payload).json()

    print(response, flush=True)
    assert response["name"] == payload["name"]

def test_del_obj(obj_id):
    # obj_id = create_obj()
    response = rq.delete(f'https://api.restful-api.dev/objects/{obj_id}')

    # print(response, flush=True)
    assert response.status_code  == 200
    response = rq.get(f'https://api.restful-api.dev/objects/{obj_id}')
    assert response.status_code  == 404