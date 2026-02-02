import math
data = [23, 25, 25, 26, 28, 30, 30, 30, 32, 35, 36, 38, 40, 42, 45]
n = len(data)
mean = sum(data) / n
print("Mean:", mean)
frequency = {}
for value in data:
    if value in frequency:
        frequency[value] += 1
    else:
        frequency[value] = 1

mode = max(frequency, key=frequency.get)
print("Mode:", mode)
variance_sum = 0
for value in data:
    variance_sum += (value - mean) ** 2
variance = variance_sum / n
print("Variance:", variance)
standard_deviation = math.sqrt(variance)
print("Standard Deviation:", standard_deviation)
