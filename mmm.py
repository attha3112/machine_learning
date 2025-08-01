import numpy as np
from scipy import stats

speed = [99,86,87,88,111,86,103,87,94,78,77,85,86]
x = np.mean(speed)
print(x)

speed2 = [99,82,87,88,107,86,102,87,94,78,76,85,85]
x = np.median(speed2)
print(x)

speed3 = [77, 78, 85, 86, 86, 86, 87, 87, 94, 98, 99, 103]
x = np.median(speed3)
print(x)

speed4 = [99,86,87,88,111,86,103,87,94,78,77,85,86]
x = stats.mode(speed4)
print(x)