from survey import NoiseMakers
msg = NoiseMakers(names= '')

print('Enter q to quit\n')
while True:
    msg.names = str(input('Enter the list of noise makers: ')).title()
    msg.store_names_of_noise_makers()
    quit = input("Enter 'q' to quit or 'c' to continue: ")
    if quit.lower() == 'q':
        break
    elif quit.lower() == 'c':
         continue
    else:
       print('logical error')
       continue
msg.show_names_of_noise_makers()


 
