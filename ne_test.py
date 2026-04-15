import requests as rq
import pytest

import allure

id = 0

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
#    print("Созданный ID объекта в Фикстуре: ",obj_id, '\n', flush=True)
    yield obj_id
    rq.delete(f'https://api.restful-api.dev/objects/{obj_id}')


def create_obj():
    global id
    payload_c = {
                    "name": "Apple 34 good",
                    "date": {
                        "year": 2025,
                        "price": 999.99,
                        "CPU model": 'i11',
                        "HD size": "2,5 TB"
                    }
                }

    response = rq.post('https://api.restful-api.dev/objects', json=payload_c)
    print('1 Статус: ', response.status_code, '\n')
    match response.status_code:
        case 200:
            print('Успешно\n')
        case 201:
            print('Создано\n')
        case 400:
            print('Плохой запрос\n')
        case 401:
            print('Не авторизован\n')
        case 403:
            print('Запрещено\n')
        case 404:
            print('Не найдено\n')
        case 405:
            print('Method Not Allowed\n')
        case 501:
            print('Ошибка сервера\n')
        case _:
            pytest.fail(f'2 Тест провален: условие не выполнено. Ошибка:{response.status_code}')

    data = response.json()
    id = data['id']
    print('ID=', id)
    Result_json = data
    # rq.get(f'https://api.restful-api.dev/objects/{id}').json()

    print('3', response, flush=True)
    print('4', data)
    print('5', Result_json, flush=True)
    if Result_json['name'] == payload_c['name']:
        print('6 Тест успешен')
    else:
        print(f" 7 Тест create повален. Ожидалось {payload_c['name']} а получено {Result_json['name']}")

#    assert Result_json['name'] == payload_c['name'], f'Тест create повален. Ожидалось {payload_c['name']} а получено {response['name']}'

"""def mod_obj():
    global id
    print('==================================================================================\n')
  #  obj_id = create_obj()
    payload_c = {
                "name": "Apple 999 good",
                "date": {
                    "year": 2025,
                    "price": 1999.99,
                    "CPU model": 'i11',
                    "HD size": "1,5 TB"
                }
            }
    print('ID=', id)
    response = rq.put(f'https://api.restful-api.dev/objects/{id}', json = payload_c)


    print('8 Статус модификация: ', response.status_code, '\n')
    if response.status_code != 200:
        pytest.fail("9 Тест провален: условие не выполнено")

    Result_json = response.json()
    #id = data['id']

    #Result_json = rq.get(f'https://api.restful-api.dev/objects/{id}').json()

    #print(response, flush=True)
    #print(data)
    print(Result_json, flush=True)
    if Result_json['name'] == payload_c['name']:
        print('10 Тест успешен')
    else:
        print(f" 11 Тест create повален. Ожидалось {payload_c['name']} а получено {Result_json['name']}")"""

create_obj()
