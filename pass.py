

# aphte le liye varibale le fir sign fir no 

#   # sab  ko combine 
#   then take user input  
#   #after that  use a for loop in range of length then password store and + with combine character ok with  random 
  
  
import random

alfa="ABCDEGGJIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
sign="!@#$%^&*()_+"
num='123456789'
alfa_num=alfa+num
all_char=alfa+sign+num
print(all_char)
while True:
 length=int(input('enter a lenght for your password:') )
 sig=input("enter yes for :!@#$%^&*()_+  otherwise no  Y/N ").lower()
 

 password=""
 for i in range(length):
    if sig=="y" :
     password=password+random.choice(all_char)
    elif sig=='n':
      password=password+random.choice(alfa_num)  
    else:
      print("invalid : WRITE y/n okkkk...")
      break
 
 print("GENERATE PASSWORD:",password)    
 
 next=input("want to continue write y  if end then write n y/n").lower()
 
 if next=='y':
  continue
 else:
    break
 