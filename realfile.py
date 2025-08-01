import pandas as pd
import numpy as np
#contoh mean dan median dari file csv
df = pd.read_csv("student_math_scores.csv")

mean_score = df['math_score'].median()
print("Rata rata nilai matematika siswa:", mean_score)

#contoh standart deviation

df = pd.read_csv("student_math_scores.csv")
standartdev = df['math_score'].std()
print("standart deviation siswa :", standartdev)

#contoh percentile
df = pd.read_csv("student_math_scores.csv")
percentile = np.percentile(df['math_score'], 25)
print("percentile ke 40 dari nilai siswa :", percentile)