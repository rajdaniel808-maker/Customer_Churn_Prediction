#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd


def create_features(df):

    df = df.copy()

    df['TenureGroup'] = pd.cut(
        df['tenure'],
        bins=[-1, 12, 24, 48, 72],
        labels=['New', 'Medium', 'Long-term', 'Very long-term']
    )

    return df


# In[ ]:




