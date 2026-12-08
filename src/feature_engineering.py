#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd


def create_features(df):

    df = df.copy()

    service_columns = [
        'PhoneService',
        'MultipleLines',
        'OnlineSecurity',
        'OnlineBackup',
        'DeviceProtection',
        'TechSupport',
        'StreamingTV',
        'StreamingMovies'
    ]

    df['TotalServices'] = (
        (df[service_columns] == 'Yes').sum(axis=1)
        + (df['InternetService'] != 'No').astype(int)
    )

    df['TenureGroup'] = pd.cut(
        df['tenure'],
        bins=[-1, 12, 24, 48, 72],
        labels=['New', 'Medium', 'Long-term', 'Very long-term']
    )

    return df


# In[ ]:




