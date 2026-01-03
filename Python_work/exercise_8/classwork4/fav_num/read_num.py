from pathlib import Path
import json

path = Path('/Users/kelvin/myrepo/python_work/exercise 8/classwork4/fav_numbers.json')
contents = path.read_text()
msg = json.loads(contents)
print(f'I know your favorite number!, it is {msg}')