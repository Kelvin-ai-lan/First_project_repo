from pathlib import Path

path = Path('/Users/kelvin/myrepo/python_work/exercise 8/pi_digits.txt')

c = path.read_text()

lines = c.splitlines()
for line in lines:
   print(line)

pi_string = ''

for line in lines:
   pi_string += line.lstrip()
print(pi_string[:52])
print(len(pi_string))

birthday = input('Enter your birthday and see if it is inside the pi digits:')

if birthday in pi_string:
   print('Your birthday is in pi digits')
else:
   print('your birthday is not')


#print(pi_string)
#print(len(pi_string))
#pi_int = int(pi_string.replace('.', ''))
#print(pi_string)






#path = Path(__file__).parent / 'pi.txt'
#contents = path.read_text().rstrip()
#print(contents)


#with open('pi_digits.txt', 'w') as p:
#    p.write('3.141592653589793238462643383279')
#path = Path('pi_digits.txt')
#contents = path.read_text()
#print(contents)





