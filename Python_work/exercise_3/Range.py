for value in range(1,5):
    print(value)#indentation
#using list function to convert the value in range into list
num = list(range(1,6))
print(num)
#Even numbers
#The range() function starts with the value 2 and then adds 2 to that value. It adds 2 repeatedly until it reaches or passes the end value, 11
even_num = list(range(2,11,2))
print(even_num)
#Odd numbers
odd_num = list(range(3,12,2))
print(odd_num)
#exponent numbers
#the lsit variable square is assigned an empty list
squares = []
#using for loop function and range function to give the range from 1-10
for value in range(1,11):
    #using exponent function **
    square=value**2
    squares.append(square) #type: ignore
    #exit indentation
print(squares)#type: ignore
                                                #LIST COMPRENSHION
#it will give you the same answer but this one is quicker
squares = [value**2 for value in range(1,11)]
print(squares)
even_num = []
for value in range(2,11,2):
    even_num.append(value)#type: ignore
print(even_num)#type: ignore
even_num = [value for value in range(2,11,2)]
print(even_num)
prime_num = []
for value in range(1,4):
    prime_num.append(value)#type: ignore
print(prime_num)#type: ignore