from pathlib import Path
import json
path = Path('/Users/kelvin/myrepo/python_work/exercise 8/json/numbers.json')
contents = path.read_text()
numbers = json.loads(contents)
print(numbers)