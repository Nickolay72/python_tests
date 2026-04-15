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
        payload_c = {
                    "name": "Apple 33 good",
                    "date": {
                        "year": 2025,
                        "price": 999.99,
                        "CPU model": 'i11',
                        "HD size": "2,5 TB"
                    }
                }

        response = rq.post('https://api.restful-api.dev/objects', json=payload_c)
        print('Статус: ', response.status_code, '\n')
        if response.status_code != 201:
            pytest.fail("Тест провален: условие не выполнено")
        assert response['name'] == payload['name']

        resjson = rq.get(f'https://api.restful-api.dev/objects/{response['id']}').json()
        print(response, flush=True)
        print(resjson, flush=True)
        print('Полученный ответ: ', response, '\n', flush=True)

        # assert response['name'] == obj_id['name'], f'Тест create повален. Ожидалось {obj_id['name']} а получено {response['name']}'





