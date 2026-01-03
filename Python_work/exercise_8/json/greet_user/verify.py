from pathlib import Path
import json

def get_stored_username(path):
    path = Path('/Users/kelvin/myrepo/python_work/exercise 8/json/greet_user/username.json')
    if path.exists():
       content = path.read_text()
       msg = json.loads(content)
       return msg
    else:
        return None
    
def get_new_username(path):
    path = Path('/Users/kelvin/myrepo/python_work/exercise 8/json/greet_user/username.json')
    username = input('Enter your name: ')
    msg = json.dumps(username)
    content = path.write_text(msg)
    print(f'Hello {username}')
    print(f'You can come back anytime to login again {username}')
    return content

    

def greet_user():
    path = Path('/Users/kelvin/myrepo/python_work/exercise 8/json/greet_user/username.json')
    msg = get_stored_username(path)
    if path.exists():
       verify = input(f'is this name correct {msg} (y/n): ')
       if verify == 'y':
          print(f'Hello {msg}')
       elif verify == 'n':
          msg = get_new_username(path)
    
    else:
        msg = get_new_username(path)
        
greet_user()



