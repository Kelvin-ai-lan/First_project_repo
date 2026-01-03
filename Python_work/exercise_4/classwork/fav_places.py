print(f'name\tplaces\n')
fav_places = {'kelvin':
              'london',
              'shane':
              'tropolia',
              'giannis':
              'new york',
}
for place in fav_places.keys():
    new = f'{place} : {fav_places[place]}'
    print(new.title())