#!/usr/bin/env python
# coding: utf-8

# In[3]:


print("Welcome to the RollerCoaster!!")
height=float(input("Please enter your height in cm: "))
if height>=120:
    print("You can ride the Roller Caoster!!")
    age=int(input("Please enter your age here: "))
    bill=0
    if age<=12:
        bill+=5
    elif 12<age<18:
        bill+=7
    elif 18<=age<=60:
        bill+=12
    else:
        print("You can ride for free")
    want_photo=(input("Enter Y to take photo on the ride else enter N: ")).upper()
    if want_photo=="Y":
        bill+=2
    print(f"Your final bill for the ride will be ${bill}")
else:
    print("Sorry, get more taller and visit us again")




# In[ ]:




