import pandas as pd
import numpy as np

data = pd.read_excel('lab2_data.xlsx',sheet_name=0)
X = data.iloc[:,1:4].values
y = data.iloc[:,4].values
# function to calculate rank using numpy
def mat_rank(x):
    return np.linalg.matrix_rank(x)
print(f"The rank of the matrix:{mat_rank(X)}")

# function to find cost using psudo inverse from numpy
def find_cost(x,y):
    return np.linalg.pinv(x).dot(y)
print(f"The Cost of the products:{find_cost(X,y)}")