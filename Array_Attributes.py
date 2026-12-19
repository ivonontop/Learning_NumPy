import numpy as np

a_mul = np.array([[1,2,3], [4,5,6], [7,8,9]])
print(np.shape(a_mul))


b_mul = np.array([[[1,2,3], [4,5,6], [7,8,9]], [[1,2,3], [4,5,6], [7,8,9]]])
print(np.shape(b_mul))



print(a_mul.ndim) # 2, This command acts as a tool that measures deepness, or dimension level if you will (I think of it as Number of Dimensions)
print(b_mul.ndim) # 3, This command acts as a tool that measures deepness, or dimension level if you will (I think of it as Number of Dimensions)

print(a_mul.size, b_mul.size)
print(a_mul.dtype, b_mul.dtype)



# # Things Learned:
# np.shape(___) basically gives you a breakdown of an array and its breakdown of rows by columns so like (3, 4), (4, 4), etc.
# The big catch to the np.shape(___) is that if the number of elements in each row that serve as columns are not the same throughout, a value error is thrown.
# If the array is three-dimensional like this then the shape will have 3 paramaters a_mul = np.array([[1,2,3], [4,5,6], [7,8,9]], [[1,2,3], [4,5,6], [7,8,9]])
# Above is (2, 3, 3)
# A good rule of thumb is that everything should be inside one Square bracket set
# __.size shows that amount of elements which is the values of shape multiplied together
# __.dtype shows the data type
