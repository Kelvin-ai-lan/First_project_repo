class Car:
   """A simple attempt to represent a car."""
   def __init__(self, make, model, year):
    """Initialize attributes to describe a car."""
    self.make = make
    self.model = model
    self.year = year
    self.odometer_reading = 8889

   def get_descriptive_name(self):
    """Return a neatly formatted descriptive name."""
    long_name = f"{self.year} {self.make} {self.model}"
    return long_name.title()
   
   def update_odometer(self,mileage):
    self.odometer_reading = mileage


   def increment_ododmeter(self, miles):
     if miles < 0: # this is to prevent negative increment
       print('you can not roll back an odometer!')
     else:
       self.odometer_reading += miles
     


   def read_odometer(self):
     print(f'This car has {self.odometer_reading} miles on it')
my_new_car = Car('Toyota', 'Venza', 2016)
print(my_new_car.get_descriptive_name())
my_new_car.update_odometer(23460)
my_new_car.read_odometer()
my_new_car.increment_ododmeter(-100)
my_new_car.read_odometer()

