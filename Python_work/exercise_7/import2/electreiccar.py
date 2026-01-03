from car import Car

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


class Electric_car(Car):
  def __init__(self, make, model, year):
    super().__init__(make, model, year)
    self.battery = Battery(40)

#my_leaf = Electric_car('Tesla', 'p70', '2024')
#print(my_leaf.get_descriptive_name())
#my_leaf.battery.describe_battery()
#my_leaf.battery.range_of_battery_size()

