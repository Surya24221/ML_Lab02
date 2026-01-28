import pandas as pd
import numpy as np

# function to clasify customers in rich and poor
def classify(y):
    ans = []
    for n in y:
        if n>200:
            ans.append("RICH")
        else:
            ans.append("POOR")
    return ans
print(f"The category each customer belongs to:{classify(y)}")