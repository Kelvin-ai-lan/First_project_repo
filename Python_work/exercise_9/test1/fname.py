def fname(firstn : str = 'kerry',  lastn: str = 'Ohanugo', midname : str = ''):
  if midname:
       fullname = (f'{firstn} {lastn} {midname}').title()
       return fullname
  else:
       fullname = (f'{firstn} {lastn}').title()
       return fullname
     

# if midname:
#        fullname = (f'{firstn} {lastn} {midname}').title()
#        return fullname
#     else:
#         fullname = (f'{firstn} {lastn}').title()
#         return fullname
#     return msg