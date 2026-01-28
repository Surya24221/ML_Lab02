import pandas as pd
import numpy as np

data = pd.read_excel('lab2_data.xlsx',sheet_name=3)
d_c = data.iloc[:2,[1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28]].values

# converting string values to numbers for processing 
def conv_to_num(data):
    for i in range(data.shape[0]):
        if data[i,1]=="Graduation" and data[i,2]=="Single":
            data[i,1] = 1
            data[i,2] = 0
    return data
numeric_data_cosine = conv_to_num(d_c)

# calculating Cosine similarity using inbuilt function from numpy
def cal_cos(data):
    return np.dot(data[0],data[1])/len(data[0])*len(data[1])
print(f"The cosine similarity between these two document vectors is :{cal_cos(numeric_data_cosine)}")

