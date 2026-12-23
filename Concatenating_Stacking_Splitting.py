import numpy as np

a = np.arange(1,11).reshape((2,5))
b = np.arange(11,21).reshape(2,5)

c = np.concatenate((a,b)) # This just concatenates, axis is default 0, for rows, axis 1 is columns, this pattern continues
# print(c)

d = np.stack((a,b), axis = 0) # This does the same as concatenation but it adds a new dimension
# print(d)

print(np.split(c, 2, axis=0))
print(np.split(c, 5, axis=1))

# first arguement is the array that needs to be split, the second arguement is how many, and the axis just refers to the axis
