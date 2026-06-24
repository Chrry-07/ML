import numpy as np

# Create a NumPy array containing integers from 1 to 20
arr = np.arange(1, 21)

# 1. Display the array
print("1. Array (1 to 20):")
print(arr)

# 2. Find the shape of the array
print("\n2. Shape of the array:")
print(arr.shape)

# 3. Find the maximum and minimum values
print("\n3. Maximum value:", arr.max())
print("   Minimum value:", arr.min())

# 4. Calculate the mean and standard deviation
print("\n4. Mean:", arr.mean())
print("   Standard Deviation:", arr.std())

# 5. Reshape the array into a 4x5 matrix
matrix = arr.reshape(4, 5)
print("\n5. Reshaped 4x5 Matrix:")
print(matrix)

# 6. Display the second row of the matrix 
# (Remember: Python uses 0-based indexing, so index 1 is the second row)
print("\n6. Second row of the matrix:")
print(matrix[1])

# 7. Display the third column of the matrix
# (Using ':' means 'all rows', and index 2 is the third column)
print("\n7. Third column of the matrix:")
print(matrix[:, 2])