from pathlib import Path as p 

path = p('/Users/kelvin/myrepo/python_work/exercise 8/exception/file/file.txt')

try:
 m = path.read_text(encoding= 'utf-8')
 print(m)

except FileNotFoundError:
 print(f'your file {path} does not exist')

else:
    # Count the approximate number of words in the file:
 words = m.split()
 num_words = len(words)
 print(f"The file {path} has about {num_words} words.")

