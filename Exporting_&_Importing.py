import numpy as np

a = np.array([[1,2,3,4,5,6],
             [7,8,9,10,11,12],
             [13,14,15,16,17,18],
             [18,19,20,21,22,23]])

np.save('myarray.npy', a)
# It saves the array as a numpy file (not really easily readable, its mainly used just for the sake of imports and exports)

b = np.load('myarray.npy')
print(b) # This loads the array from my directory

np.savetxt('myarray.csv', a)
# It does the same exact thing but it gives us a csv instead.
# A delimiter arguement also exists in order to change the seperating character


c = np.loadtxt('myarray.csv')
print(c) # This reads the text in the csv file and copies it as a numpy array
# Oddly this converts the values into floating point for some odd reason, I wonder why

