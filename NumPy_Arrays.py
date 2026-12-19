import numpy as np

a = np.array([1.0,2,3,4,5])
print(a)
print(type(a)) 

b_mul = np.array([(1,2,3),(4,5,6),(7,8,9)])


print(b_mul)
print(b_mul[0,1])

# Things Learned:


# In a numpy array, if one element which is part of a normal one-dimensional array is changed, then everything changes.
# So if in a one-dimensional array one element is a float or a string, then the rest will match it

# You can laos print handselected elements from a 2 dimensional list for example:
# b_mul = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(b_mul[0, 2])

# The orginal type of arrays no matter the dimension is numpy.ndarry for now at least...

# Numpy arrays are not printed with commas but instead with spaces: [1 2 3 4 5] instead of [1, 2, 3, 4, 5]

# numpy arrays must contain only homogenous data types (IT REALLY LIKES USING LISTS, ESPECIALLY WHEN ARRAYS BECOME 2-DIMENSIONAL)
# To back my point above, I set a 2-dimeonsial array with only tuples and it auto converted with lists and gave me a value error when i gave it a set
#In NumPy, doing array[x, y] accesses the element at row x and column y of a 2D array (or selects along the first two axes of a higher-dimensional array).


# 2. Slicing (Rows, Columns, or Sub-grids)

# You can replace x or y with a colon (:) or a slice (start:stop) to grab entire sections instead of a single item:
# • arr[x, :]: Selects the entire row x.
# • arr[:, y]: Selects the entire column y.
# • arr[0:2, 1:3]: Selects rows 0 through 1, and columns 1 through 2.

# 3. Higher Dimensions (3D+)

# If your array has more than two dimensions (e.g., a 3D array with shape (depth, rows, columns)), arr[x, y] indexes the first two dimensions and returns the remaining sub-array along the third dimension.

# 4. arr[x, y] vs. arr[x][y]

# While both return the same value for single integers, arr[x, y] is faster and cleaner in NumPy:
# • arr[x, y] does a single lookup directly in memory.
# • arr[x][y] creates an intermediate array for row x first, then indexes y from that temporary array.
