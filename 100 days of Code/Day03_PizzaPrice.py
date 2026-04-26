#!/usr/bin/env python
# coding: utf-8

# In[3]:


print("Welcome to python pizza deliveries")
size=(input("What size pizza do you want? S,M or L: ")).upper()
bill=0
if size =="S":
    bill+=15
elif size =="M":
    bill+=20
elif size=="L":
    bill+=25
else:
    print("You have entered the wrong input")

pepperoni=(input("Do you want pepperoni on your pizza? Y or N: ")).upper()
if pepperoni =="Y":
    if size=="S":
        bill+=2
else:
    bill+=3

extra_cheese=(input("Do you want extra cheese Y or N?: ")).upper()
if extra_cheese=="Y":
    bill+=1

print(f"The final bill for your order would be: ${bill}")


# In[ ]:




