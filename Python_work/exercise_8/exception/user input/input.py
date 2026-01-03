print('Enter any number and i will divide both of them')
while True:
    msg  = int(input('Enter any integer: '))
    msn = int(input('Enter another integer: '))
    msm = input("\n Type 'c' to continue or 'q' to quit: ")
    if msm.lower() == 'q':
        try:
            mmm = msg/msn
            print(mmm)
            break
        except ZeroDivisionError:
            print("You can't divide by zero\n")
            continue
    
    elif msm.lower() == 'c':
        try:
            mmm = msg/msn
            print(mmm)
            continue
        except ZeroDivisionError:
            print("You can't divide by zero")
            continue
    
    else:
        print('logical error')
        continue
    

    
