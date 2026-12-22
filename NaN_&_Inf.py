import numpy as np

print(np.nan)
print(np.inf)

print(np.isinf(np.inf)) # True
print(np.isnan(np.nan)) # True

# nan basically means not a number
# inf is a shortened term for infinite
# these two act as placeholders for their acutal values or presecnce
# for example if 1/0 was present in an numpy array, you write that as inf instead of getting an error thrown

try:
    print(np.isnan(np.sqrt(-1)))
except:
    print('An exception has been caught')

try:
    print(np.isinf(1/0))
except ZeroDivisionError:
    print('ZeroDivisionError has been caught')