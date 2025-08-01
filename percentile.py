import numpy as np
from scipy import stats

ages = [5,31,43,48,50,41,7,11,15,39,80,82,32,2,8,6,25,36,27,61,31]
x = np.percentile(ages, 75)
print(x)

#task
data = [15, 22, 29, 35, 41, 47, 53, 59, 65, 71, 77]
x = np.percentile(data, 35)
print(x)