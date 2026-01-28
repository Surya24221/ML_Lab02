import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_excel('lab2_data.xlsx',sheet_name=1)
print(f"The mean of the column D:{np.mean(data.iloc[:,3].values)} and variance of the column D:{np.var(data.iloc[:,3].values)}")

# function to calculate mean manually
def own_mean(x):
    x = list(x)
    l = len(x)
    return sum(x)/l
print(f"The mean of the column D with own function :{own_mean(data.iloc[:,3].values)}")
# function to calculate variance manually
def own_var(x):
    m = own_mean(x)
    x = list(x)
    return sum((xi - m)**2 for xi in x) / len(x)
print(f"The variance of the column D with own function :{own_var(data.iloc[:,3].values)}")

wed_prices = data[data["Day"]=="Wed"].iloc[:,3].values
def wed_mean(x):
    return np.mean(x)
print(f"Mean of the wednesday prices :{wed_mean(wed_prices)}")

apr_prices = data[data["Month"]=="Apr"].iloc[:,3].values
def apr_mean(x):
    return np.mean(x)
print(f"Mean on the april prices :{apr_mean(apr_prices)}")

loss_fn = lambda x : x<0
loss = loss_fn(data.iloc[:,8].values)
probability = len(loss[loss == True])/len(data.iloc[:,8])
print(f"the probability of the loss over the stock : {probability}")

profit_fn = lambda x: x>0
profit = profit_fn(data[data["Day"]=="Wed"].iloc[:,8].values)
probability_profit = len(profit[profit == True])/len(data.iloc[:,8])
print(f"the probability of getting the profit on wednesdays : {probability_profit}")

probability_it_is_wed = len(data[data["Day"]=="Wed"])/len(data.iloc[:,1])
print(f"the probability is : {probability_profit/probability_it_is_wed}")

chg_data = data.iloc[:,8].values
day_of_week_data = data.iloc[:,2].values
def scatter_plot(x,y):
    plt.scatter(chg_data,day_of_week_data)
    plt.xlabel("chg%")
    plt.ylabel("day of the week")
    plt.title("chg% vs day of the week")
    plt.show()
scatter_plot(chg_data,day_of_week_data)
