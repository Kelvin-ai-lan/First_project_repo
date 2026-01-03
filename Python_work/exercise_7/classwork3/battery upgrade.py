class Battery:
  def __init__(self, battery_size):
    self.battery_size = battery_size

  def describe_battery(self):
    print(f'The battery size is {self.battery_size}KWH')
  
  def range_of_battery_size(self):
      if self.battery_size == 40:
       range = 150
       msg = f'This car can go up to {range} miles on full range'
       print(msg)
   
      elif self.battery_size == 60:
       range = 225
       msg = f'This car can go up to {range} miles on full range'
       print(msg)
 
 # def upgrade_battery(self):
  #  if self.battery_size == 40:
   #   range =  225
    #  print(f'This car battery has been upgraded from 40-KMH to 60-KMH')
     # msg = f'This car can now go up to {range} miles on full range'
      #print(msg)
    #else:
     # print('This car battery does not need to be upgraded')

  def upgrade_battery(self):
    self.battery_size = 60


class Car:
   """A simple attempt to represent a car."""
   def __init__(self, make, model, year):
    """Initialize attributes to describe a car."""
    self.make = make
    self.model = model
    self.year = year
    self.odometer_reading = 13
    self.battery = Battery(60)

   def get_descriptive_name(self):
    """Return a neatly formatted descriptive name."""
    long_name = f"\n{self.year} {self.make} {self.model}"
    return long_name.title()
   
   def update_odometer(self,mileage):
    if mileage >= self.odometer_reading:
     self.odometer_reading = mileage
    else:
      print('you can not roll back the odometer')

   def increment_ododmeter(self, miles):
     self.odometer_reading += miles
    
   def read_odometer(self):
     print(f'This car has {self.odometer_reading} miles on it')
my_new_car = Car('audi', 'a4', 2024)
print(my_new_car.get_descriptive_name())
my_new_car.update_odometer(14)
my_new_car.read_odometer()
my_new_car.increment_ododmeter(10)
my_new_car.read_odometer()
my_new_car.battery.describe_battery()
my_new_car.battery.range_of_battery_size()



class Electric_car(Car):
  def __init__(self, make, model, year):
    super().__init__(make, model, year)
    self.battery = Battery(40)

my_leaf = Electric_car('Tesla', 'p70', '2024')
print(my_leaf.get_descriptive_name())
my_leaf.battery.describe_battery()
my_leaf.battery.range_of_battery_size()
my_leaf.battery.upgrade_battery()
my_leaf.battery.describe_battery()
my_leaf.battery.range_of_battery_size()

