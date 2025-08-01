import numpy as np
from scipy import stats
speed = [86, 87, 88,86, 87, 85, 86]
x = np.std(speed)
print(x)

time_s1 = [30.2, 29.5, 29.4, 29.6, 29.3, 29.5, 29.2, 29.4, 29.7, 29.5]
x = np.std(time_s1)
x = np.mean(time_s1)
print(x)

verstappen_lap_times = [
    90.5, 90.3, 90.7, 91.0, 90.2,
    90.4, 90.9, 90.1, 90.8, 90.6
]
x = np.std(verstappen_lap_times)
y = np.mean(verstappen_lap_times)
print("Standart Deviation Max = ", x)
print("Rata rata waktu lap max = ", y)


terri_time = [
    [134, 131, 131, 129, 128, 128, 129]
]
x = np.std(terri_time)
print("Standart deviation terri time =", x)