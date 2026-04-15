import requests as rq
import pytest
import allure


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
    print("Созданный ID объекта в Фикстуре: ",obj_id, '\n', flush=True)
    yield obj_id
    rq.delete(f'https://api.restful-api.dev/objects/{obj_id}')

def test_create_obj():
    payload = {
                "name": "Apple 66 good",
                "date": {
                    "year": 2025,
                    "price": 999.99,
                    "CPU model": 'i11',
                    "HD size": "2,5 TB"
                }
            }

    response = rq.post('https://api.restful-api.dev/objects', json=payload).json()
    print(response, flush=True)
    assert response['name'] == payload['name']


