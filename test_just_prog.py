import requests as rq
import pytest
import sys
import argparse
import allure


#import allure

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

with allure.step('Создание нового объекта'):
    def test_create_obj():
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
            case 501:
                print('Ошибка сервера\n')
            case _:
                pytest.fail(f"2 Тест провален: условие не выполнено. Ошибка:{ response.status_code}")

        data = response.json()
        id = data['id']
        print('ID=', id)
        Result_json = data
        # rq.get(f'https://api.restful-api.dev/objects/{id}').json()

        print('3 То что должно быть:', payload_c, flush=True)
        print('4 То что стало:', data)
        print('5 То что стало:', response, flush=True)
        if Result_json['name'] == payload_c['name']:
            print('6 Тест успешен')
        else:
            print(f" 7 Тест create повален. Ожидалось {payload_c['name']} а получено {Result_json['name']}")

    #    assert Result_json['name'] == payload_c['name'], f'Тест create повален. Ожидалось {payload_c['name']} а получено {response['name']}'

with allure.step('Изменение ранее озданного объекта'):
    def test_mod_obj():
        global id
        print('==================================================================================\n')
      #  obj_id = create_obj()
        payload_c = {
                    "name": "Apple 2026 very good",
                    "date": {
                        "year": 2025,
                        "price": 1999.99,
                        "CPU model": 'i11',
                        "HD size": "1,5 TB"
                    }
                }
        print('ID=', id)
        response = rq.put(f'https://api.restful-api.dev/objects/{id}', json = payload_c)
        Result_json = response.json()

        print('8 Статус модификация: ', response.status_code, '\n')
    #    assert response.status_code == 200, "9 Тест провален: условие не выполнено"
        try:
            assert response.status_code == 200
        except AssertionError as error:
            # Принудительно помечаем шаг или тест как Broken в Allure
            with allure.step("Не выполнена модификация"):
                print("9 Тест провален: условие не выполнено")
                # Код ниже заставит Allure считать это поломкой теста, а не багом продукта
                raise AssertionError("Не выполнена модификация") from error

    #    if response.status_code != 200:
    #        pytest.fail("9 Тест провален: условие не выполнено")
    #    else:
    #        print('8_1 Тест успешен')


        print(Result_json, flush=True)
        try: assert Result_json['name'] == payload_c['name']
        #    print('10 Тест успешен')
        except AssertionError as error:
            with allure.step("Не выполнена модификация"):
                print(f" 11 Тест modify повален. Ожидалось {payload_c['name']} а получено {Result_json['name']}")
                raise AssertionError(f" 11 Тест modify повален. Ожидалось {payload_c['name']} а получено {Result_json['name']}")

test_create_obj()
test_mod_obj()

