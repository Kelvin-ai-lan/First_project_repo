age = input("Please enter your age:")
num_age = int(age)
while True:
    if num_age < 3:
        print("Your ticket is free")
        break
    elif num_age >= 3 and num_age <= 12:
        print("Your ticket cost $10")
        break
    elif num_age > 12:
        print("Your ticket cost $15")
        break
    else:
        break
    
