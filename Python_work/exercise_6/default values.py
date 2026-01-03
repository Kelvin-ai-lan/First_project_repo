def about_me(name: str, age: int, gender: str = 'male'):
    '''About me'''
    print(f'My name is {name.title()}, i am a {gender.title()}, i am {age} years old.')
about_me(name='kelvin', age= 21)
about_me(age= 22, name = 'lota')

def describe_pet(animal_type: str,pet_name: str = 'willie'):
 """Display information about a pet."""
 print(f"\nI have a {animal_type}.")
 print(f"My {animal_type}'s name is {pet_name.title()}.")
describe_pet('dog')