# # x = []
# # print(type(x))
# # print(dir(x))
# # b = {}
# # print(type(b))
# # print(dir(b))

# # total = 0
# # count = 0

# # while True:
# #     msg = (input('Enter a number: '))
# #     if msg == 'quit' : break
# #     value = float(msg)
# #     total += value
# #     count += 1

# # average = total/count
# # print('Average:',average)


# # num = []

# # while True:
# #     msg = input('Enter a number:')
# #     if msg == 'quit': break
# #     value = float(msg)
# #     num.append(value)
# # average = sum(num)/len(num)
# # print('Average: ',average)


# # abc = 'kelvin elochukwu                           ohanugo'
# # cab = (abc.split())
# # print(cab)
# # print(len(cab))
# # print(cab[1])


# for letter in 'banana':
#     print(letter)


# Slice = ['M','o','n','t','y','p','y','t','h','o','n']
# print(Slice[6:7])

# Slice = 'Monty Python'
# print(Slice[7:])

# String Concatenation
# a = 'Hello'
# b = a + ' ' + 'There'
# print(b)

# fruit = 'banana'
# if 'n' in fruit:
#     print('Found it')

# word = 'banana'

# if word == 'banana':
#     print('All right, bananas.')

# if word < 'bananas':
#     print('Your word ' + word + ', comes before bananas.')
# elif word > 'bananas':
#     print('Your word,'+ word + ', comes after bananas.')
# else:
#     print('All right, bananas.')

# stuff = 'Hello World'
# find = stuff.find('H')
# print(find)
# msg = stuff.find(' ', find)
# print(msg)
# msn = stuff[find : msg]
# print(msn)


# name = 'Dexter Morgan'
# msg = name.replace('Morgan', 'The Devil')
# print(name)
# print(msg)


# jumbo = '   lol   '
# print(jumbo)
# print(jumbo.lstrip())
# print(jumbo.rstrip())

# line = 'Kelvin Ohanugo'
# print(line.startswith('Kelvin'))
# print(line.endswith('Ohanugo'))


# x = 'kdsbn'
# print(type(x))
# x = 'ibqinqi'
# print(type(x))

# from pathlib import Path
# p = Path('/Users/kelvin/myrepo/python_work/exercise 8/pi_digits.txt')
# c = p.read_text()
# count = 0
# for x in c:
#     count += 1

# print(f'Numbers of lines: {count}')


# friends = ['kelvin', 'jerry', 'koop', 'larry']
# for friend in friends:
#     print('Happy new month:', friend)
# print('\n')

# for i in range(len(friends)):
#     friend = friends[i]
#     print('Happy new month:', friend)

# a = [1,3,5,6]
# b = [2,4,5,6]
# c = a + b
# print(c)

# while True:
#     x = 0
#     x -= 1
#     print(x)
#     if x > 0:
#         break
#     else:
#         break
n = 1000

point_number = range(0, n)

print(type(point_number))