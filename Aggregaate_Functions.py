import numpy as np

a = np.array([[1,2,3,4,5,6],
              [7,8,9,10,11,12],
              [13,14,15,16,17,18],
              [18,19,20,21,22,23]])

print(a.min())
print(a.max())
print(a.mean())
print(a.std()) # Standard Deviation
print(a.sum())
print(np.median(a)) # This one's different watch out
# The functions listed above are mostly self-explanatory