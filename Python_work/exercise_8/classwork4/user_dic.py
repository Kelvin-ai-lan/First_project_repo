from pathlib import Path
import json

path = Path('/Users/kelvin/myrepo/python_work/exercise 8/classwork4/userdic.json')

if path.exists():
    content = path.read_text()
    msg = json.loads(content)
    print(f'....These is your information displayed.....\n')
    print(msg)

else:
    userinfo = {}
    #general = []
    #general .append(userinfo)
    user = input('What is your username? \n')
    user_age = int(input('\nWhat is your age? \n'))
    user_occupation = input('\nWhat is your occupation? \n')
    user_occupation.title()
    userinfo['Username'] = user
    userinfo['Age'] = user_age
    userinfo['Occupation'] = user_occupation
    
    with open(path, 'a') as file:
         m = json.dumps(userinfo)
         n = file.write(f'{m}')
    
    print(f'Your information is being stored {user}')
    
    
