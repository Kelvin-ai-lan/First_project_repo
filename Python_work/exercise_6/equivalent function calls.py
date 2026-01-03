def about_me(name: str, age: int, gender: str = 'male'):
    '''About me'''
    print(f'My name is {name.title()}, i am a {gender.title()}, i am {age} years old.')
about_me(name='kelvin', age= 21)
about_me(age= 21, name='kelvin',)
about_me(gender = 'female',name='kelvin', age= 21) # if you don't want to use default value
about_me(name='kelvin', age= 21, gender='male')
