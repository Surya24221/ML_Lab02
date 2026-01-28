import pandas as pd
import numpy as np

data = pd.read_excel('lab2_data.xlsx',sheet_name=3)
b_d = data.iloc[[0,1],[5,20,21,22,23,24,25,28]]

# to calculate frequency counts for data vectors
def cal_f(data):
    f00 = 0
    f01 = 0
    f10 = 0
    f11 = 0
    for i in range(b_d.shape[1]):
        if b_d.iloc[0,i] and b_d.iloc[1,i] == 0:
            f00+=1
        elif b_d.iloc[0,i]==0 and b_d.iloc[1,i]==1:
            f01+=1
        elif b_d.iloc[0,i]==1 and b_d.iloc[1,i]==0:
            f10+=1
        else:
            f11+=1
    return f00,f01,f10,f11
f00,f01,f10,f11 = cal_f(b_d)

# function to quantify  similarity between 2 objects
def cal_jc_smc(f00,f01,f10,f11):
    jc = f11/(f01+f10+f11)
    smc = (f00+f11)/(f00+f01+f10+f11)
    return jc,smc
jc,smc = cal_jc_smc(f00,f01,f10,f11)
print(f"jc : {jc} and smc : {smc}")