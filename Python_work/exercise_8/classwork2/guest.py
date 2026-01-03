from pathlib import Path

while True:
    msg = input('Enter your name:')
    msg = msg.title()
    #g = []
    #g.append(msg)
    path = Path('guest')
    with open(path, 'a') as file:
        w = file.write(f'{msg}\n')
    q = input("\nType 'q' to quit or 'c' to continue: ")
    if q.lower() == 'q':
      try:
        #m.strip()
        print('\n........The guest have been recorded..........\n')
        print(w)
    
      #for h in g:
          #print(h)
        break
      except FileNotFoundError:
         print('File not found pls continue')
         continue
    elif q == 'c':
         #print(w)
         continue
    else:
        print('logical error')
        continue
   
    