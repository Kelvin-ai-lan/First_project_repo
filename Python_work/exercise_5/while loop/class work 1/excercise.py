print('\t\tWelcome to Deli Sandwitch\n')
sandwitch_orders = ['pastrami sandwitch', 'chicken sandwitch', 'pastrami sandwitch', 'pizza sandwitch', 'pastrami sandwitch']
finished_sandwitches = []
print('These are your orders:\n')
for order in sandwitch_orders:
    print(f'{order}\n')
print('\nDeli has run out of pastrami sandwitch\n')
while 'pastrami sandwitch' in sandwitch_orders:
      sandwitch_orders.remove('pastrami sandwitch')
for sandwitch_order in sandwitch_orders:
        print(f'your {sandwitch_order} is already processing\n')
        finished_sandwitches.append(sandwitch_order)

print('Packaging your orders....\n')
for finished_sandwitch in finished_sandwitches:
        print(f'This {finished_sandwitch} is finished\n')
print('\nYour order has finished')

       
    
   
