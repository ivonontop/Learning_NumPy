import numpy as np

a = np.arange(1,21).reshape(4,5)

print(a.shape)
print(a.reshape((5,4)))
print(a.reshape((20,1)))
print(a.reshape((20,)))

# Reshape just reshapes into a comptabile shape according to the amount of elements, however, note that _, is not the same is _, 1


# a.resize() works the exact same but does it immediatly instead of having to assign it again to apply the change

print(a.flatten()) # works just like a.reshape(20,) it just converts it into a one-dimensional array THIS DOES NOT APPLY IT IMMEDIETLY
# a.ravel() is the exact same but it applys the change immedietly
# a.flat is just a property that refers to a flattened version of an array

b = np.arange(1, 21).reshape(4,5)

print('\nTranspose is below\n---------------------------------------\n')

print(b.transpose()) # This function swaps the rows and columns, as seen in the output
# b.T is an attribute of the numpy array that also gives it's transposed version

