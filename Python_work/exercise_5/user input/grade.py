grade = input(('Enter your score:'))
grade = int(grade)
if grade >= 0 and grade <= 44:
    print('you got an F')
elif grade >=45 and grade <=49:
    print('you got a E')
elif grade >=50 and grade <=59:
    print('you got a D')
elif grade >=60 and grade <=69:
    print('you got a C')
elif grade >=70 and grade <=79:
    print('you got an B')
elif grade >=80 and grade <=89:
    print('you got an A')
elif grade >=90 and grade <=100:
    print('you got an A*')