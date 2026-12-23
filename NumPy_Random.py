import numpy as np

number = np.random.randint(10,15) # Possible Values from 10-14
number = np.random.randint(10) # Possible Values from 0-9

# So far this is looking very simmaler to python random

random_array = np.random.randint(100, size=(2,3,4)) # this is how we can generate a random array (give a size)
print(random_array)

numbers = np.random.choice([10, 20, 30, 40, 50], size=(5, 10))
print(numbers)