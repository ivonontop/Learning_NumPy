import numpy as np

l1 = [1,2,3,4,5]
l2 = [6,7,8,9,0]

a = np.array(l1)
b = np.array(l2)

print(l1 * 5) # This will just repeat the list 5 times over
print(a * 5) # this will scale up each element by 5x

# print(l1 + 5) # Throws an Error
print(a + 5) # Adds 5 to each element  

print(l1 + l2) # concatents the list
print(a + b) # adds each element at the same respective index together so its 7, 8, 11, 13, 5 (THEY MUST HAVE THE SAME NUMBER OF ELEMENTS)

print(a * b) # multiplies each elementers at the same respective index together so its 6, 14, 24, 36, 0 (THEY MUST HAVE THE SAME NUMBER OF ELEMENTS)

# DIVIDING TWO NUMPY ARRAYS ALSO WORKS BUT IT WILL NOT WORK WITH ZERO AS YOU CANNOT DIVIDE BY ZERO

# dividing, multiplying, and subtracting lists do not work, but they work with numpy arrays

# There is some compatibility issues you can face with varying shapes so you must be wary of them

# There are way more operations that can be done (refer to numpy documentation)