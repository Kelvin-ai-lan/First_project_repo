cities = {'lagos':
          {
            'country': 'nigeria',
            'population': '3 million',
            'facts': 'lagos was the capital of nigeria'
          },

          'New york':
          {
            'country': 'united states',
            'population': '4 million',
            'facts': 'New york poesses a grear statue called statue of liberty'
          },

          'london':
          {
            'country': 'England',
            'population': '2 million',
            'facts': 'london is the pride of england'
          },        
}
print('\tCountries and their stats\n')

for city, stats in cities.items():
    print(f'City: {city.title()}\n')
    print(f'Country: {stats['country']}\n')
    print(f'population: {stats['population']}\n')
    print(f'facts: {stats['facts']}\n')
    
    
    
    
    

