def car(manufacturer: str, model_name: str, **other_details):
    '''A car'''
    other_details['manufacturer'] = manufacturer
    other_details['Model name'] = model_name
    
    return other_details
cars = car('Mercedes Benz', 'Amg Giwagon', color = 'Black', year = 2024, loaded_gun = False)
print(cars)