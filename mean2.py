data = [12, 15, 18, 20, 22, 25, 28, 30]
print("Dataset:", data)
total = 0
count = 0

for value in data:
    total += value
    count += 1

mean_manual = total / count
print("Mean (Manual Method):", mean_manual)
import numpy as np

mean_numpy = np.mean(data)
print("Mean (NumPy):", mean_numpy)
