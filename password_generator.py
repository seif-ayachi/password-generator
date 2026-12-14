import random
s1 = []

s2 = []

special = "!@#$%^&*()-_=+[];:,.?/"


numbers = "0123456789"
   

s3 = list(special)

s4 = list(numbers)


for i in range (26):

    
    s1.append(chr(i+65));


    s2.append(chr(i+97));


carac = s1 + s2 + s3 + s4

n= int(input("lenght(12-16):")) 

while not (12<=n<=16):
    n= int(input("lenght(12-16):")) 

password = ""

for i in range (n):
    password+=random.choice(carac)

print(password)