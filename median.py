data = [12, 15, 18, 20, 22, 25, 28, 30]
print("Dataset:", data)
total = 0
count = 0

for value in data:
    total += value
    count += 1

mean_manual = total / count
print("Mean (Manual):", mean_manual)
data_sorted = data.copy()
data_sorted.sort()

n = len(data_sorted)

if n % 2 == 1:
    median_manual = data_sorted[n // 2]
else:
    median_manual = (data_sorted[n//2 - 1] + data_sorted[n//2]) / 2

print("Median (Manual):", median_manual)
import numpy as np

mean_numpy = np.mean(data)
median_numpy = np.median(data)

print("Mean (NumPy):", mean_numpy)
print("Median (NumPy):", median_numpy)
