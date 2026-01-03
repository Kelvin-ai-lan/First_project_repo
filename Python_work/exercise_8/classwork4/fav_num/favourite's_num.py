# from pathlib import Path
# #import json

# fav_nums = [7, 10, 20, 47]

# path = Path('/Users/kelvin/myrepo/python_work/exercise 8/classwork4/fav_numbers.json')
# with open(path,'a') as file:
#     for fav_num in fav_nums:
#         #content = json.dumps(fav_num)
#         msg = file.write(f'{fav_num}\n')



from pathlib import Path
import json

fav_nums = [7, 10, 20, 47]

path = Path('/Users/kelvin/myrepo/python_work/exercise 8/classwork4/fav_numbers.json')
content = json.dumps(fav_nums)
msg = path.write_text(content)

