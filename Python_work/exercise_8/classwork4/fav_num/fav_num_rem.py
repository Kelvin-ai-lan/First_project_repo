from pathlib import Path
import json


def get_user():
     path = Path('/Users/kelvin/myrepo/python_work/exercise 8/classwork4/faumbers.json')
     if path.exists():
         content = path.read_text()
         fav_nums = json.loads(content)
         print(f'I know your favorite number!, it is {fav_nums}')
     else:
          fav_nums = []
     fav_num = int(input('Enter your favourite numbers: '))
     fav_nums.append(fav_num)
     path.write_text(json.dumps(fav_nums))
     print(f'your favourite numbers are now {fav_nums}')

get_user()


# from pathlib import Path
# import json

# def get_user():
#     path = Path('/Users/kelvin/myrepo/python_work/exercise 8/classwork4/fav_numbers.json')

#     # Load previous numbers if the file exists
#     if path.exists():
#         content = path.read_text()
#         fav_nums = json.loads(content)
#         print(f"I know your favourite numbers: {fav_nums}")
#     else:
#         fav_nums = []

#     # Always ask for a new number
#     fav_num = int(input('Enter your new favourite number: '))
#     fav_nums.append(fav_num)

#     # Save updated list
#     path.write_text(json.dumps(fav_nums))

#     print(f"Your updated favourite numbers are: {fav_nums}")

# get_user()