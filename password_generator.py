# Random Password Generator in Python

import random
import string

# Allowed possible values
# A to Z
# a to z
# 0 to 9
# special characters

caps = list(string.ascii_uppercase)
lower = list(string.ascii_lowercase)
digits = [str(i) for i in range(10)]
special = ['!','@','#','$','%','&','*','_']

all = caps + lower + digits + special


password = ''
length=int(input('Enter length of password : '))

for i in range(length):
    password += random.choice(all)

print('Passowrd is: ', password)    