#def full_name(first_name: str, surname: str):
#    full_name = f'{first_name} {surname}'
#    return full_name.title()
#print("Please enter your name")
#while True:
#    fname = input('\nEnter your name:')
#    sname = input('Enter your surname:')
#    name = full_name(fname,sname)
#    print(f'\nHello {name.title()}')
#    quit = input("\nYou can choose to quit by typing 'close' or continue by typing 'continue':")
#    quit.lower()
#    if quit == 'close':
#        break
#    elif quit == 'continue':
#        continue
#    else:
#        print('logical error')
#        break


def users(name: str, gender: str):
    '''Login users'''
    uis = {'name': name, 'sex': gender}
    return uis
while True:
    print("Please enter your name and gender:")
    name1 = input('name:')
    gender1 = input('sex:')
    usero = users(name1,gender1)
    print(usero)
    quit = input("\nYou can choose to quit by typing 'close' or continue by typing 'continue':").lower()
    if quit == 'close':
        break
    elif quit == 'continue':
        continue
    else:
        print('logical error')
        break

    