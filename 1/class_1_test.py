
import json
import requests as rq

load_file_path = 'example.txt'

class All_Test():

    def __init__( self, site_name, load_file_path ):
        self.file_path = load_file_path
        self.site_name = site_name
        self.file_data = self.read_data()
        print(self.file_data)
        self.country = self.file_data['Country']
        self.max_temp = self.file_data['max_temp']

    def read_data(self):
        with open('self.file_path', 'r') as my_file:
        # file_data = json.loads(my_file.read())
        # or
        self.file_data = json.load(my_file)
        return json.load(my_file)

    try:
        with open(load_file_path, 'r', encoding='utf-8') as my_file:
            content = my_file.read()
            print(content)
    except FileNotFoundError:
        print(f"Error: The file '{load_file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

fi