# Modifying an attribute value diretcly
#class Car:
 #  """A simple attempt to represent a car."""
  # def __init__(self, make, model, year):
   # """Initialize attributes to describe a car."""
    #self.make = make
    #self.model = model
    #self.year = year
    #self.odometer_reading = 0

   #def get_descriptive_name(self):
    #"""Return a neatly formatted descriptive name."""
    #long_name = f"{self.year} {self.make} {self.model}"
    #return long_name.title()
   
   #def read_odometer(self):
    # print(f'This car has {self.odometer_reading} miles in it')
#my_new_car = Car('audi', 'a4', 2024)
#print(my_new_car.get_descriptive_name())
#my_new_car.odometer_reading = 89
#my_new_car.read_odometer()

# Modifying an Attribute’s Value Through a Method

#class Car:
 #  """A simple attempt to represent a car."""
  # def __init__(self, make, model, year):
 #   """Initialize attributes to describe a car."""
#    self.make = make
 #   self.model = model
  #  self.year = year

   #def get_descriptive_name(self):
    #"""Return a neatly formatted descriptive name."""
    #long_name = f"{self.year} {self.make} {self.model}"
  #  return long_name.title()
   
  # def update_odometer(self,mileage):
  #  self.odometer_reading = mileage
   
  # def read_odometer(self):
  #   print(f'This car has {self.odometer_reading} miles on it')
#my_new_car = Car('audi', 'a4', 2024)
#print(my_new_car.get_descriptive_name())
#my_new_car.update_odometer(23)
#my_new_car.read_odometer()


# Modfying an attribute value through a method and using logic
class Car:
   """A simple attempt to represent a car."""
   def __init__(self, make, model, year):
    """Initialize attributes to describe a car."""
    self.make = make
    self.model = model
    self.year = year
    self.odometer_reading = 13

   def get_descriptive_name(self):
    """Return a neatly formatted descriptive name."""
    long_name = f"{self.year} {self.make} {self.model}"
    return long_name.title()
   
   def update_odometer(self,mileage):
    if mileage >= self.odometer_reading:
     self.odometer_reading = mileage
    else:
      print('you can not roll back the odometer')

# increment it
   def increment_ododmeter(self, miles):
     self.odometer_reading += miles

   def read_odometer(self):
     print(f'This car has {self.odometer_reading} miles on it')
my_new_car = Car('audi', 'a4', 2024)
print(my_new_car.get_descriptive_name())
my_new_car.update_odometer(3)
my_new_car.read_odometer()
my_new_car.increment_ododmeter(10)
my_new_car.read_odometer()





