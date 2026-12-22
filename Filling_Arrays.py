import numpy as np

a = np.full((2,3,4), 9)
print(a)

# Expected Output:
# [[[9 9 9 9][9 9 9 9][9 9 9 9]], [[9 9 9 9][9 9 9 9][9 9 9 9]]]
# The output matched our expected output

b = np.zeros((2,3,4))
print(b)

# Expected Output will be the same as before but just with zeros now
# The output was almost identical to our expected output, however it came out as 0. (float) instead of 0

c = np.ones((2,3,4))
print(c)

# Expected Output will be the same but with 1.0 now
# The output was identical to the expected output


d = np.empty((2,2,2))
print(d)

# this function is different to fill zeros or ones as it instead allocates space for values (it basically reserves the space without initialization)

x_values = np.arange(0, 1005, 5)
print(x_values)

x_values = np.linspace(0, 100, 4)
print(x_values)

# The arange method is basically simmaler to normal python ranges (start, stop, step)
# The linspace method distributes a start stop range over _ values, so putting in (0, 100, 4) in it would result in (0., 33.33. 66.66667, 100.)

