# even number

# using list

#even_num = [num for num in range(2,10,2)]
#print(even_num)

#even_num = []
#for num in range(2,10,2):
#   even_num.append(num)
#print(even_num)

# using continue loop
even_num = 0
while even_num < 10:
    even_num += 1
    if even_num % 2 == 1:
        continue
    
    print(even_num)