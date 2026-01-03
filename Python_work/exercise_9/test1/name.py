import fname

while True:
    fn = (input('Enter your first name: '))
    ln = (input('Enter your last name: '))
    quit = input("Type 'q' to quit or 'c' to continue: ").lower()
    if quit == 'c':
        msg = fname.fname(fn, ln)
        print(msg)
        continue
    
    elif quit == 'q':
        msg = fname.fname(fn, ln)
        print(msg)
        break
        
    

