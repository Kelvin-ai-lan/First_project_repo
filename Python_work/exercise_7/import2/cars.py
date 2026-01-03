from car import Battery,Car as modern_car

msg = modern_car('Audi', 'hji', '2019')
print(msg.get_descriptive_name())
msg = Battery(40)
msg.describe_battery()
msg.range_of_battery_size()


from electreiccar import Battery, Electric_car as Future_car

msg = Future_car('Ponto', '9kk', 2090)
print(msg.get_descriptive_name())
ms = Battery(60) 
ms.describe_battery()
ms.range_of_battery_size()

