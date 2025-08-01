import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

x = np.random.uniform(0.0, 5.0, 250)

plt.hist(x, 5)
plt.show()

x = np.random.uniform(0.0, 5.0, 100000)
plt.hist(x, 100)
plt.show()