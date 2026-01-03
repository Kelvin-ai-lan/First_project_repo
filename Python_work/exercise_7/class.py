class Car:
    def __init__(self,name: str,price):
          self.name = name
          self.price = price
    
    def distance(self):
         print(f'My {self.name} can acclerate up to 700 km/hr')
    
    def reverse(self):
         print(f'my {self.name} can reverse')

 
    
my_car = Car('Venza', '25,000,000 naira')
print(f'The name of my car is {my_car.name}')
print(f'The price is {my_car.price}')



your_car = Car('Benz', '100,000,000 naira')
print(f'The name of your car is {your_car.name}')
print(f'It is worth {your_car.price}')
your_car.reverse()
