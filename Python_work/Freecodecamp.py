#_x=5

# while _x > 0: # as long x is greater than 0
#     print(_x)
#     _x = _x - 1# as long as x is greater than 0 substract the number by one until it is not greater than 0
# print('Blastoff!')

# x= 'Hello '  'There'
# print (type(8))

# print(type(1.0))
# print(type(''))
# print(type(None))
# print(type(True))
# print(10/2)
# print(type(5))


# msg = int(input('Europe floor? '))
# msn = msg + 1
# print('US floor', msn)

# for i in range(5):
#     print(f'\n{i}')
#     if i > 2:
#         print('Bigger than 2')
    
#     print('Done with i:*7y', i)
# print('\nAll done')

# try:
#    name = 'Hello Kelvin'
#    num = int(name)
 
# except:
#    num = -1

# print('First', num)

    

# try:
#    name = 47
#    num = int(name)


# except:
#    num = -1

# print('Second', num)


# msg = max('Hello world')
# print(msg)

# mg = min('Hello world')
# print(mg)


#  while True:
#     line = input('> ')
#     if line == '#':
#         continue
#     if line.lower() == 'done':
#         break
#     print(line)
# print('Done!')

# max_num = [i for i in range(0, 101)]
# print('These are the numbers: \n')
# for m in max_num:
#     print(m)
# print('\nThe Maxinum number is', max(max_num))


# largest_so_far = -1
# print('Before', largest_so_far)
# for the_num in [9, 41, 12, 3, 74, 15]:
#     if the_num > largest_so_far:
#        largest_so_far = the_num
#     print(largest_so_far, the_num)
# print('After', largest_so_far)

# sum = 0
# count = 0
# print('Before', count, sum)

# for the_num in range(0,101):
#     count += 1
#     sum += the_num
#     print(count, the_num, sum)
# print('After', count, sum, sum/count)

# found = False
# print('Before', found)
# for value in [9, 41, 12, 3, 74, 15]:
#     if value == 3:
#         found = True
#         print(True, value)
#     print(found, value)
# print('After', found)

# smallert_so_far = None
# print('Before', smallert_so_far)
# for value in [9, 41, 12, 3, 74, 15]:
#     if smallert_so_far is None:
#         smallert_so_far = value
#     elif value < smallert_so_far:
#         smallert_so_far = value
#     print(smallert_so_far, value)
# print('After', smallert_so_far)

# fruit = 'Watermelon'
# index = 0

# while index < len(fruit):
#     letter = fruit[index]
#     print(index, letter)
#     index += 1

# fruit = 'banana'
# count = 0
# for letter in fruit:
#     if letter == 'a':
#         count += 1
# print(count)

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

# x = []
# print(type(x))
# print(dir(x))
# b = {}
# print(type(b))
# print(dir(b))

# total = 0
# count = 0

# while True:
#     msg = (input('Enter a number: '))
#     if msg == 'quit' : break
#     value = float(msg)
#     total += value
#     count += 1

# average = total/count
# print('Average:',average)


# num = []

# while True:
#     msg = input('Enter a number:')
#     if msg == 'quit': break
#     value = float(msg)
#     num.append(value)
# average = sum(num)/len(num)
# print('Average: ',average)


# abc = 'kelvin;elochukwu;ohanugo'
# cab = (abc.split(''))
# print(cab)
# print(len(cab))
# print(cab[0])

# from pathlib import Path

# p = Path('/Users/kelvin/myrepo/python_work/name.txt')
# msg = open(p,'r')
# for line in msg:
#     line = line.rstrip()
#     if not line.startswith('i') : continue
#     words = line.split()
#     print(words[2])

# diti = {}
# diti['p'] = 0
# diti['n'] = 8
# print(diti)


# name = {'name' : 'kelvin Ohanugo', 'name1' : 'Julian Olko', 'name2' : 'Sylvester daniel' }

# names = ['john terry', 'lota ohanugo', 'gerald steve']

# count = 0

# for nam in names:
#     if nam not in name:
#        count += 1
#        name[f'name{count}'] = nam
    
#     if nam in names:
#         x = name.get(f'name{count}', 0)
#         print(x)
            
# print(name)

# counts = {}
# print('Enter your words')
# line = input('')
# words = line.split()
# print('Words: ', words)
# print('Counting....')
# for word in words:
#     counts[word] = counts.get(word, 0) + 1
# print(counts)

# bigword = None
# bigcount = None

# for word,count in counts.items():
#     if bigcount is None or count > bigcount:
#         bigword = word
#         bigcount = count
    
# print(bigword,bigcount)


# count = {'chuck' : 1, 'fred' : 42, 'jan' : 100}
# for k,c in count.items():
#     print(k, c)

# print(list(count))
# print(count.values())
# print(count.keys())
# print(count.items())


# counts = {}
# print('Enter your words')
# line = input('')
# words = line.split()
# print('Words: ', words)
# print('Counting....')
# for word in words:
#     if word in counts:
#         print(word)
#         counts[word] = counts[word] + 1
#         print(counts[word])
#         print('....Existing....\n')

#     else:
#         print(word)
#         counts[word] = 1
#         print(counts[word])
#         print('....New....\n')
    
# maxi = None
# word1 = None
# for w in words:    
#     if maxi is None or counts[w] > maxi:
#         maxi = counts[w]
#         word1 = w
# print('Maximum :', maxi,'which is', word1)
    
  
# r = tuple()
# print(dir(r))

# (a, b, c) = (99, 100, '%')
# print(b,c)

# d = {}
# d['h'] = 'i'
# d['j'] = 'k'

# for l,m in d.items(): print(l,m)

# tup = d.items()
# print(tup)

# print(('junior', 'kerkez', 'salah') > ('aola', 'papino', 'papilo'))


# d = [{'a': 100, 'b': 1000, 'c': 10000}]
# for a in d:
#     for b,c in a.items():
#         print(f'{b}:{c}')

# m = ['p', 'a', 'l']
# m.sort(reverse=True)
# print(m)

# counts = {}
# with open(p,'r'):
#     m = p.read_text()
#     for c in m:
#         l = c.split()
#         for k in l:
#             counts[k] = counts.get(k,0) + 1

# j = []
# for i, n in counts.items():
#     a = (n, i)
#     j.append(a)

# f = sorted(j,reverse=True)

# for q,w in f:
#     print(w,q)


# c = {'a':100, 'b': 90, 'c': 700}
# b = sorted([(v,k) for k,v in c.items()])
# print(b)

from pathlib import Path
p = Path('/Users/kelvin/myrepo/python_work/name.txt')

# # using re.search()
# import re
# with open(p, 'r'):
#     k = p.read_text()
#     for m in k: 
#         m = m.rstrip()
#         if re.search('i',m):
#             print(m)


#  using find()
# with open(p, 'r'):
#     k = p.read_text()
#     for m in k:
#         m = m.rstrip()
#         if m.find('i') >= 0:
#             print(m)

#  using startwith()
# with open(p, 'r'):
#     k = p.read_text()
#     for m in k:
#         m = m.rstrip()
#         if m.startswith('i'):
#             print(m)
# import re
# x = 'My 2 favourite numbers are 7 and 10 j yatch vanilla'
# y = re.findall('[0-9]+', x)
# u = re.findall('[Myfavourite]+', x)
# print(u)
# print(y)

# with open(p, 'r'):
#     m = p.read_text()
#     o = re.findall('[0-9]+', m)
#     print(o)

# import re

# x = 'From: Using.iop@loop the gh : character'
# y = re.findall('^F.+?g', x)
# print(y)
#import re
#x = 'kelvin and chris@o i too know okay so bla bla jurk&ish kiiiii operate too kopp loop junish joshp'
# y = re.findall(r'\S+(@\S+)', x)
# print(y)
# k = x.find('v')
# v = x.find('nd', k)
# print(v)
# a = x[v+1:12]
# print(a)

#b = x.split()
# b = x.split()
# l = b[10]
# print(l)
# j = l.split('k')
# print(j)
# print(j[1])
# j = n[1]
# print(j)
#l = j.split('@')
#print(l[1]) 
# g = re.findall('k([^ ]*)',x)
# print(g)

#reveal = re.findall('^kelvin .*&([^ ]*)',x)

# with open(p,'r'):
#     msg = p.read_text()
#     elist = []
#     for msn in msg:
#         msn = msn.rstrip()
#         msa = re.findall('[0-9.]+', msn)
#         if len(msa) != 1: continue
#         num = float(msa[0])
#         elist.append(num)
#     print('Maximum: ', max(elist))


# x = 'My goal is to earn $10000.000 or more per week'
# msg = re.findall(r'\$[0-9.]+', x)
# print(msg)

# import json

# input = '''[
#  {  "id" : "001",
#     "x" : "2",
#     "name": "chuck"
#  },
#  {
#      "id" : "009",
#      "x"  : "7",
#      "name" : "chuck"
#  }
# ]'''

# info = json.loads(input)
# print('User count:', len(info))
# for item in info:
#     print('Name', item['name'])
#     print('ID', item['id'])
#     print('Attribute', item['x'])

class P:
    def __init__(self):
        self.lol = 0
    
    def incre(self):
        self.lol += 1
        print('So far', self.lol)
        
    
   
class Q(P):
    def __init__(self):
        self.points = 0
    def decre(self):
        self.points -= 0
        print('So far', self.points )
        

v = Q()
v.decre()
s = P()
s.incre()
s.incre()
