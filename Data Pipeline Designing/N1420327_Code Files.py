#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import random
import time


# In[2]:


# Loaded the Dataset
df = pd.read_csv(r"C:\Users\Thanula\Desktop\OneDrive - Nottingham Trent University\Data Science MSC\Block 02\Big Data\Assignment\ai4i2020.csv")


# In[3]:


# Cleaned column names
df.columns = df.columns.str.strip()

print(df.head())
print(df.info())


# In[4]:


df.describe()


# In[5]:


cols = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
    "Machine failure"]

# Correlation matrix
corr = df[cols].corr()


plt.figure(figsize=(8,6))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)

plt.title("Correlation Heatmap")
plt.show()


# In[6]:


#Process Temperature Distribution by Machine Failure

plt.figure()
sns.boxplot(x="Machine failure", y="Process temperature [K]", data=df)
plt.title("Process Temperature Distribution by Machine Failure")
plt.xlabel("Machine Failure (0 = No, 1 = Yes)")
plt.ylabel("Process Temperature (K)")
plt.show()


# In[8]:


#Temperature Alert Generation stimulating dataflow from sensors with batches of 50 datapoints in 0.5s each with genearator ID list

batch_size = 50
alerts = []

for i in range(0, len(df), batch_size):
    batch = df.iloc[i:i+batch_size]
    
    # Anomaly condition (high temperature)
    anomaly = batch[batch["Process temperature [K]"] > 310]
    
    if not anomaly.empty:
        print("⚠️ ALERT: High temperature detected")
        
        # Use Product ID as generator ID
        affected = anomaly["Product ID"].unique()
        print("Affected Generators:", list(affected))
        
        alerts.append(affected)
    
    time.sleep(0.5)


# In[9]:


# Random Forest Classification for Predictin failure

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

# Features
X = df[[
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
]]

# Target
y = df["Machine failure"]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

print(classification_report(y_test, y_pred))


# In[ ]:




