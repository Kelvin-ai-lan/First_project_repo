def full_name(first_name: str, last_name: str, other_name: str= ''):
    """Return a dictionary"""
    full_name = {'first name': first_name, 'surname': last_name, 'other name':other_name}
    return full_name
#name = full_name('kelvin', 'ohanugo', 'elochukwu')
#print(name)

#def full_name(first_name: str, last_name: str, other_name: str= ''):
#     """Return a dictionary"""
#     if other_name:
#        fname = {'first name': first_name, 'surname': last_name,'other name':other_name}
#     else:
#        fname =  {'first name': first_name, 'surname': last_name, }
#     return fname
#name = full_name('kelvin', 'ohanugo')
#print(name)
#name = full_name('kelvin', 'ohanugo', 'elochukwu')
#print(name)
def full_name8(first_name: str, last_name: str, age=None): #type: ignore # none is use when there is no apecific value in the parameter
    """Return a dictionary"""
    full_name= {'first name': first_name, 'surname': last_name,}
    if age:
     full_name['age'] = age
    return full_name
#name = full_name8('kelvin', 'ohanugo', age= 60)
#print(name)
     

#def full_name(first_name: str, last_name: str, age: int = 20):
#    """Return a dictionary"""
#    full_name = {'first name': first_name, 'surname': last_name, 'age': age}
#    return full_name
#name = full_name('kelvin', 'ohanugo',)
#print(name)
     



#from typing import Optional
#def full_name(first_name: str, last_name: str, age:Optional[int]= None): # none is use when there is no apecific value in the parameter
 #   """Return a dictionary"""
  #  full_name: dict[str, str | int] = {'first name': first_name, 'surname': last_name,}
   # if age:
    # full_name['age'] = age
    #return full_name
#name = full_name('kelvin', 'ohanugo', age= 60)
#print(name)
     