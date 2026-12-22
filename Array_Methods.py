import numpy as np

a = np.array([[1,2,3],
              [4,5,6]])

print(a)

# a = np.append(a, [7,8,9])
# a = np.insert(a, 0, 0)

# print(a)

# The append and insert method automatically convert it into a one-dimensional array if an axis is not specified


print(np.delete(a, 1)) # will delete the number 2 and output [1 3 4 5 6]
print(np.delete(a, 1, 0)) # setting the axis to zero will target rows and this will delete the row at index 1
print(np.delete(a, 1, 1)) # setting the axis to one will target columns and this will detete the column at index 1

# Axies refer to the index in the shape tuple of arrays (that is helpful info for multidimension arrays)
