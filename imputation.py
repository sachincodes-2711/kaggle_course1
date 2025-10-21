import pandas as pd
import numpy as np

table3 = pd.DataFrame({'Age': [25,30,np.nan , 42 , 34 ,np.nan],
                      'Salary':[20000, 43000 , 23000 , 70000, np.nan , 40000 ]})

#writing function to calculate mean
def get_mean(column):
    total = 0
    frequency = 0
    for value in column:
        if not pd.isnull(value):
            total += value
            frequency += 1
    return total/frequency

def impute_missing(df):
    for col in df.columns:
        if df[col].dtype in ['float64', 'int64']:
            # Numeric: use mean
            mean_val = get_mean(df[col])
            df[col] = [val if not pd.isna(val) else mean_val for val in df[col]]
        else:
            pass
    return df

table3 = impute_missing(table3)
print(table3)
