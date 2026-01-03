#def full_name(first_name: str, surname: str, othername: str= '',):
 #   full_name = f'{first_name} {surname} {othername}'
#    return full_name.title()
#name = full_name('kelvin', 'ohanugo', 'elochukwu')
#print(name)

# another method
def full_name(first_name: str, surname: str, othername: str='',):
   if othername:
     full_name = f'{first_name} {surname} {othername}'
   else:
     full_name = f'{first_name} {surname}'
   return full_name.title()
#name = full_name('kelvin', 'ohanugo')
#print(name)
#name = full_name('kelvin', 'ohanugo', 'elochukwu')
#print(name)

#def full_name(first_name: str, surname: str, othername: str= '',):
#    full_name = f'{first_name} {surname} {othername}'
#    return full_name.title()
#name = full_name('kelvin', 'ohanugo', 'elochukwu')
#print(name)
#name = full_name('micheal', 'jordan', 'hijah')
#print(name)
