def city_names(name_of_city: str, country: str):
    '''Name of city and it's country'''
    city = f'city: {name_of_city} \tcountry: {country}'
    return city.title()
cities = city_names('Chicago', 'USA')
cities1 = city_names('lagos', 'Nigeria')
cities2 = city_names('paris', 'france')
print(f'{cities}\n{cities1}\n{cities2}')
    