import numpy as np

arr = np.array([
    [4, 1, 7],
    [2, 9, 3]
])

col_max = np.max(arr, axis=0)

print("Array:")
print(arr)
print("Column-wise maximum:", col_max)
