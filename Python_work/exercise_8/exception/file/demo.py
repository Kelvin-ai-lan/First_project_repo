from pathlib import Path as p 


def count_words(file):
  ''' Count the approximate number of words in the file'''
  try:
   lion = p(file)
   m = lion.read_text()
   print(m)

  except FileNotFoundError:
   print(f'your file {file} does not exist')

  else:
    words = m.split()
    read = len(words)
    print(f"The file {lion} has about {read} words.")
    


path = ('/Users/kelvin/myrepo/python_work/exercise 8/exception/file/file.txt')
l = ('/Users/kelvin/myrepo/python_work/exercise 8/exception/file/GOT.txt')
op = ('/Users/kelvin/myrepo/python_work/exercise 8/exception/file/key.txt')
yat = ('/Users/kelvin/myrepo/python_work/exercise 8/exception/file/uniform.txt')


files = [path, l, op, yat]
for file in files:
    count_words(file)


