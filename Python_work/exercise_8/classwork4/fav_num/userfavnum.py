from pathlib import Path
import json

def greet_user_name():
  path = Path('/Users/kelvin/myrepo/python_work/exercise 8/classwork4/fanmbers.json')
  if path.exists():
    content = path.read_text()
    fav_num = json.loads(content)
    print(f'These is your favourite number {fav_num}')

  else:
    fav_nums = []
  
    while True:
        path = Path('/Users/kelvin/myrepo/python_work/exercise 8/classwork4/fanmbers.json')
        fav_num = int(input('Enter your number:'))
        fav_nums.append(fav_num)
        path.write_text(json.dumps(fav_nums))
        condition = input("Type 'q' to quit or type 'c' to continue: ")
        if condition.lower() == 'q':
            print(f'your fav number {fav_num} is saved!')
            break
        elif condition.lower() == 'c':
            continue

greet_user_name()

        
           


        