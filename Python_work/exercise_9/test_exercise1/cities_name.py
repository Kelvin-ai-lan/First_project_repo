def city_name_and_country(country_name : str, country_city: str, population = ''):
    '''Your country name and a city of the country'''
    if population:
      msg = f'{country_name}, {country_city}, {population}'.title()
      return msg
    
    else:
       msg = f'{country_name}, {country_city}'.title()
       return msg