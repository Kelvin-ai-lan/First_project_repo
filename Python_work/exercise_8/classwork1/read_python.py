from pathlib import Path

c = Path('/Users/kelvin/myrepo/python_work/exercise 8/classwork1/learning_python.txt')

lines = c.read_text()
#print(lines)


replace = lines.replace('learnt', "didn't learn",  )
#print(replace)



read = '' 

lines  = lines.splitlines()#
print(lines)

for line in lines:
  read += f'{line}\n'
print(read)
