
import json
import requests as rq
#import self

site = 'https://api.restful-api.dev/objects'

class All_tests():

    def __init__( self, site_name,  load_file_name):

        self.site_name = site_name
        self.load_file_name = load_file_name
        self.read_data(self.load_file_name)

        #print("Каков тест: ", self.file_data[1]["id"])


    def read_data(self, js_file):

        try:
            with open(js_file, 'r', encoding="utf-8") as my_file:
                self.file_data = json.load(my_file)
                #print("первая проверка", self.file_data)
                return self.file_data
        except FileNotFoundError:
            print(f"Error: The file '{my_file}' was not found.")
        except Exception as e:
            print(f"An error occurred: {e}")


file_name_input = input("Введите имя файла с параметрами json для теста: ")
first_try = All_tests(site, file_name_input)


#print(first_try.file_data[0]["action"])
lineN = 0
response = None
for line in first_try.file_data:
    print(line)
    match first_try.file_data[lineN]["action"]:
        case "POST":
            response = rq.post(site, json=first_try.file_data[lineN]).json()
        case "PATCH":
            response = rq.patch(site, json=first_try.file_data[lineN]).json()
        case "GET":
            response = rq.get(site, json=first_try.file_data[lineN]).json()
        #case "DELETE":
        #    response = rq.delete(site, json=first_try.file_data[lineN]).json()
        case _:
            response = "В ответе Ничего нет!"
            print("Введена некорректноя команда:", first_try.file_data[lineN]["action"] )
    print(response)
    lineN=lineN+1

    # for line in self.file_name:
    #     print(line)



