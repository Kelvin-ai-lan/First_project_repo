num = input('Enter a number to check if the number is a multiple of ten:')
num = int(num)
if 10 % num == 0:
    print(f'This number {num} is a multiple of ten')
else:
    print(f'This number {num} is not a multiple of ten')
