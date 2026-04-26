#!/usr/bin/env python
# coding: utf-8

# In[1]:


rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
import random
game=[rock,paper,scissors]
my_choice=int(input("Enter 0 for Rock,1 for Paper and 2 for Scissors: \n"))
pc_choice=random.randint(0,2)
print("You Chose: \n", game[my_choice])
print("PC Chose: \n", game[pc_choice])
if my_choice==0 and pc_choice==2:
    print("You Win!!")
elif my_choice==1 and pc_choice==0:
    print("You Win!!")
elif my_choice==2 and pc_choice==1:
    print("You Win!!")
elif my_choice==pc_choice:
    print("Draw")
elif my_choice==2 and pc_choice==0:
    print("You Loose!!")
elif my_choice==0 and pc_choice==1:
    print("You Loose!!")
elif my_choice==1 and pc_choice==2:
    print("You Loose!!")
else:
    print("Incorrect Input. You Loose!!")


# In[ ]:




