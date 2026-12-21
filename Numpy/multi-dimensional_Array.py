import numpy as np

#2D Array
array = np.array([['A','B','C'], ['E','F','G'], ['H','J','K']])
print(array.ndim) #2

#3D Array
array = np.array([[['A','B','C'], ['E','F','G'], ['H','J','K']],
                  [['L','M','N'], ['O','P','Q'], ['R','S','T']],
                  [['U','V','W'], ['X','Y','Z'], [' ',' ',' ']]])
print(array.ndim) #3

print(array.shape) #(3, 3, 3)

#chain Indexing  (layer, row, column)
print(array[1,1,1]) #P

#Print 3 letter word using chain indexing
word = array[0,0,0] + array[1,2,1] + array[1,2,1]
print(word)