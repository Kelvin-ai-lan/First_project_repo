#def make_album(artist_name: str, album_title: str):
  #  '''Album'''
  #  album = {'name of artist': artist_name,'album title': album_title}
 #   return album
#albums = make_album('Davido', "Timeless")
#albums1 = make_album('Metro Boomin', 'Heroes and Villians')
#albums2 = make_album('omah lay', 'soweto')
#a = (f'{albums}\n{albums1}\n{albums2}')
#print(a.title()


def make_album(artist_name: str, album_title: str, num= None):
    '''Album'''
    album = {'name of artist': artist_name,'album title': album_title, 'number of songs': num}
    return album
albums = make_album('Davido', "Timeless", 17)
albums1 = make_album('Metro Boomin', 'Heroes and Villians',20)
albums2 = make_album('omah lay', 'soweto',18)
a = (f'{albums}\n{albums1}\n{albums2}')
print(a.title())
