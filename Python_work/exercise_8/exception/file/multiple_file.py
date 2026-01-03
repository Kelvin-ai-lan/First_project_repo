from pathlib import Path as p 


def count_words(var,var1,var2,var3):
  ''' Count the approximate number of words in the file'''

  files = [var,var1,var2,var3]
  
  for file in files:
      path = p(file)
      try:
         m = path.read_text(encoding= 'utf-8')
         print(m)
     
      except FileNotFoundError:
          pass
           # print(f'your file {path} does not exist')
   
      else:
           words = m.split()
           num_words = len(words)

           print(f"The file {path} has about {num_words} words.")

var = ('/Users/kelvin/myrepo/python_work/exercise 8/exception/file/file.txt')
var1 = ('/Users/kelvin/myrepo/python_work/exercise 8/exception/file/GOT.txt')
var2 = ('/Users/kelvin/myrepo/python_work/exercise 8/exception/file/key.txt')
var3 = ('/Users/kelvin/myrepo/python_work/exercise 8/exception/file/uniform.txt')


count_words(var, var1,var2,var3)