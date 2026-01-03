# from pathlib import Path
# import json
# path = Path('/Users/kelvin/myrepo/python_work/exercise 8/json/greet_user/username.json')
# if path.exists():
#     contents = path.read_text()
#     username = json.loads(contents)
#     print(f"Welcome back, {username}!")
# else:
#     username = input("What is your name? ")
#     contents = json.dumps(username)
#     path.write_text(contents)
#     print(f"We'll remember you when you come back, {username}!")


from pathlib import Path
import json
path = Path('/Users/kelvin/myrepo/python_work/exercise 8/json/greet_user/username.json')

try:
    contents = path.read_text()
    username = json.loads(contents)
    print(f"Welcome back, {username}!")

except FileNotFoundError:
    username = input("What is your name? ")
    contents = json.dumps(username)
    path.write_text(contents)
    print(f"We'll remember you when you come back, {username}!")
    