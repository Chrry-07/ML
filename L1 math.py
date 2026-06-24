import numpy as np

# Create the NumPy arrays
A = np.array([10, 20, 30, 40, 50])
B = np.array([5, 10, 15, 20, 25])

# 1. Addition of A and B
print("1. Addition (A + B):")
print(A + B)

# 2. Subtraction of B from A
print("\n2. Subtraction (A - B):")
print(A - B)

# 3. Element-wise multiplication
print("\n3. Multiplication (A * B):")
print(A * B)

# 4. Element-wise division
print("\n4. Division (A / B):")
print(A / B)

# 5. Find the sum of all elements in A
print("\n5. Sum of elements in A:")
print(A.sum())