active = True
while active:
      name = input('Enter your name:')
      name = name.title()
      place = input('\nif you could visit one place in this world where would you go?\n')
      place = place.title()
      print(f'{name} would like to go to {place}')
      close = input('\nyou can type quit to close the program or type continue to continue the program:')
      close = close.lower()
      if close == 'quit':
            break
      elif close == 'continue':
            continue
      else:
            print('logical error')
            break
      