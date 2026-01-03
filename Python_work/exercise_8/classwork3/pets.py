# from pathlib import Path as pet



# msg = ('/Users/kelvin/myrepo/python_work/exercise 8/classwork3/cat.txt')
# msn = ('/Users/kelvin/myrepo/python_work/exercise 8/classwork3/dog.txt')

# pet_files = [msg, msn]

# for file in pet_files:
#     msm = pet(file)
#     mss = msm.read_text()
#     print(mss)

# This file is availabe in the code



from pathlib import Path as pet


def read_pets(file):

   
 try:
     msm = pet(file)
     mss = msm.read_text()
     print(mss)

 except FileNotFoundError:
       pass
       #print(f'The file {file} does not exist')
     

msg = ('/Users/kelvin/myrepo/python_work/exercise 8/classwork3/cat.txt')
msn = ('/Users/kelvin/myrepo/python_work/exercise 8/classwork3/dog.txt')

pet_files = [msg, msn]
for file in pet_files:
    read_pets(file)
       
      
  


