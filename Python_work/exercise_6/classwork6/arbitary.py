#def desired_laptop(*laptop_specs):
 #"""Print the list of toppings that have been requested."""
 #print(laptop_specs)
#desired_laptop('nvidia RTX 4050', '32G RAM', 'OLED Screen', 'Ultra i9', '2TB SSD', 'Triple cooling fans')

#def specs(*laptop_specs):
 #'''My desired spec'''
 #print('\nThis is the specs of a laptop that i want:')
 #for spec in laptop_specs:
 # print(f'- {spec}')
#specs('nvidia RTX 4050', '32G RAM', 'OLED Screen', 'Ultra i9', '2TB SSD', 'Triple cooling fans')



# Mixing Positional and Arbitrary Arguments

#def specs(size,*laptop_specs):
 #'''My desired spec'''
 #print('\nThis is the specs of a laptop that i want:')
 #print(f'- {size}')
 #for spec in laptop_specs:
 # print(f'- {spec}')
#specs('17 inches','nvidia RTX 4050', '32G RAM', 'OLED Screen', 'Ultra i9', '2TB SSD', 'Triple cooling fans')


# Using Arbitrary Keyword Arguments

#def account_details(first_name: str, surname: str, other_name: str, BVN: int, **account):
 #  account['First name'] = first_name
  # account['other names'] = other_name
   # account['BVN'] = BVN
   # acc.update(account)
   # return acc
#acc = {}
#acco = account_details('kelvin', 'ohanugo', 'elochukwu', 22666147, address = '29th akinwale shittu', next_of_kin = 'Ohanugo')
#print(acco)


# To make it in order ( result)

def account_details(first_name: str, surname: str, other_name: str, BVN: int, **account):
    '''Opening bank account'''
    acc['First name'] = first_name
    acc['surname'] = surname
    acc['other names'] = other_name
    acc['BVN'] = BVN
    acc.update(account) # Add extra keyword argument after 
    return acc



acc = {}
#acco = account_details('kelvin', 'ohanugo', 'elochukwu', 22669147, address = '29th akinwale shittu', next_of_kin = 'Ohanugo')
#print(acco)



