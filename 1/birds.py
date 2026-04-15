class Bird:
    wings = True
    beak = True
    plumage = True

    def fly(self):
        print('Машу, лечу')

    def walk(self):
        print('как-то ходит')
        pass

class Sparrow(Bird):
      size = 'small'

      def walk(self):
         print('Прыг-прыги')

class Duck(Bird):

     def walk(self):
         print('Шагаю')
chizik = Sparrow()
utka = Duck

import json
with open('','r') as my_file:
    # file_data = json.loads(my_file.read())
    # or
    file_data = json.load(my_file)
print(file_data[Country])

class CountryData():
    def __init__(self, file_path):
        self.file_path = file_path
        self.file_data = self.read_data()
        self.country = self.file_data['Country']
        self.max_temp = self.file_data['max_temp']

    def read_data(self):
        with open('self.file_path', 'r') as my_file:
        # file_data = json.loads(my_file.read())
        # or
        # file_data = json.load(my_file)
        return json.load(my_file)

class CountryDatawithsunnydays(CountryData):
    def open(self, file_path):
        super().__init__(file_path)
        self.sunny_days = self.file_data['']

egypt = CountryData("data/egypy.json")
sweden = CountryData("data/sweden.json")
print(egypt.)
print(sweden.)