
#def trouble_makers(names:list[str]):
   # for name in names:
  #      message = f'{name.title()} is causing trouble'
 #       print(message)
#names1 = ['kelvin', 'junior', 'liwizz']
#trouble_makers(names1)


# from typing import Literal
#def trouble_makers(names: tuple[Literal['kelvin'],Literal['junior'], Literal['liwizz']]):
 #   for name in names:
  #      message = f'{name.title()} is causing trouble'
   #     print(message)
   # names1 = ('kelvin', 'junior', 'liwizz')
#trouble_makers(names1)


# Modfying a list in a function
# without a function

# Cars that needs to be imported
#imported_cars = ['Mercedez benz Gle 450 ', 'Lexus 600', 'Toyota Highlander 2025 platinium', 'Merecdez Benz AMG 600']
#location = 'Nigeria'
#exported_cars = []

#while imported_cars:
 #   car = imported_cars.pop(3)
  #  car1 = imported_cars.pop(2)
   # car2 = imported_cars.pop(1)
   # car3 = imported_cars.pop(0)
  #  exported_cars.append(car)
 #   exported_cars.append(car1)
 #   exported_cars.append(car2)
 #   exported_cars.append(car3)
    #for exported_car in exported_cars:
     #   msg = f'{exported_car} is being imported to {location}'
      #  print(msg)
    
# correct way
imported_cars = ['Mercedez benz Gle 450 ', 'Lexus 600', 'Toyota Highlander 2025 platinium', 'Merecdez Benz AMG 600']
location = 'Nigeria'
exported_cars = []

#while imported_cars:
    #transporting_cars = imported_cars.pop()
   # print(f'imoporting {transporting_cars.title()}')
 #   exported_cars.append(transporting_cars)
#print('\nThe following cars are being exported from overseas\n')
#for exported_car in exported_cars:
   # msg = f'{exported_car} is being imported to {location}'
  #  print(msg)



# using function

def cars(imported_cars: list[str], exported_cars: list[str]):
    '''Transporting cars to nigeria'''
    message = []
    while imported_cars:
      transporting_cars = imported_cars.pop()
      exported_cars.append(transporting_cars)
      msg = (f'importing {transporting_cars.title()}')
      message.append(msg)
    return exported_cars, message
    
  
def show_imported_cars(exported_cars: list[str], location='Nigeria'):
    message = []
    print('\nThe following cars are being exported from overseas\n')
    for exported_car in exported_cars:
       msg = f'{exported_car} is being imported to {location}'
       message.append(msg)
    return message
imported_cars = ['Mercedez benz Gle 450 ', 'Lexus 600', 'Toyota Highlander 2025 platinium', 'Merecdez Benz AMG 600']
exported_cars = []
j, h = cars(imported_cars, exported_cars)
print(j)
for ms in h:
   print(ms)
export = show_imported_cars(j)
for exports in export:
   print(exports)









