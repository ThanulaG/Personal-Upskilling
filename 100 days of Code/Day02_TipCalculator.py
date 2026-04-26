#!/usr/bin/env python
# coding: utf-8

# In[1]:


print("Welcome to the tip calculator!")
bill=float(input("What is the total bill amount: \n"))
tip=int(input("How much of a tip do you want to give? 10%,12% or 15%\n"))
percentage=tip/100
people=int(input("How many people to split the bill? \n"))
per_person=round((bill+(bill*percentage))/people,2)
print(f"Each person should pay: {per_person}")


# In[ ]:




