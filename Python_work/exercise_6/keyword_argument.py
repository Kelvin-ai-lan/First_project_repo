#def about_me(name, age):
 #   '''About me'''
  #  print(f'My name is {name}, i am {age} years old.')
#about_me(21, 'kelvin')
#about_me(22, 'lota')


# keyword argument
def about_me(name: str, age: int):
    '''About me'''
    print(f'My name is {name.title()}, i am {age} years old.')
