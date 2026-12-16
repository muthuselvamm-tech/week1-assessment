#!/usr/bin/env python
# coding: utf-8

# # Week 1 Assessment: Employee Analysis
# Analysis of `employees.csv` using Pandas.

# ## 1. Load the data

# In[1]:


import pandas as pd
from pathlib import Path

# works from notebooks/ (notebook) and from the repo root (exported .py)
path = Path("C:\\Users\\HP\\Downloads\\WA4\\employees.csv")
if not path.exists():
    path = Path("C:\\Users\\HP\\Downloads\\WA4\\employees.csv")

df = pd.read_csv(path)
df.head()


# ## 2. Overview

# In[2]:


print("Rows, columns:", df.shape)
df.describe()


# ## 3. Salary by department

# In[3]:


dept = df.groupby("department").agg(
    headcount=("id", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max"),
).round(2)
dept


# ## 4. Employees by city

# In[4]:


print(df["city"].value_counts())
df[df["city"] == "Chennai"]


# ## 5. Speed check with %timeit
# How fast is the department average calculation?

# In[5]:


get_ipython().run_line_magic('timeit', 'df.groupby("department")["salary"].mean()')


# ## 6. Findings
# - 8 employees work across 4 departments and 3 cities.
# - Average salary is 58,500 and the median is 56,000.
# - IT is the largest team (3); Finance has the highest average (90,000) and Sales the lowest (41,000).
# - Chennai has the most employees (4 of 8).
# - Highest paid is Karthik (Finance, Mumbai, 90,000); lowest is Arun (Sales, Chennai, 30,000).
