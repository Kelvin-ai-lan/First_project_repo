def make_album(artist_name: str, album_title: str):
    '''Album'''
    album = {'name of artist': artist_name,'album title': album_title}
    return album
while True:
    artist = input('Enter album artist:')
    album1 = input('Enter album title:')
    
    albumz = make_album(artist.title(), album1.title())
    print(albumz)

    quit = input("Type 'quit' to cancel the program or 'continue' to continue the program:")
    quit.lower
    if quit == 'quit':
        break
    elif quit == 'continue':
        continue
    else:
        print('Logical error')
