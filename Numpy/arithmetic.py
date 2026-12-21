import numpy as np

#Scalar Arithmetic

array = np.array([1,2,3])

print(array+1)
print(array - 2)
print(array * 3)
print(array / 2)
print()

# Vectorized math functions

print(np.sqrt(array)) #Square root
print(np.round(array)) #Roundoff
print(np.pi) #decimal value of pi


# Calculate area using numpy
radii = np.array([1,2,3])
print(np.pi * radii ** 2)
print()

#Element-wise arithmetic
array1 = np.array([1,2,3])
array2 = np.array([4,5,6])

print(array1 + array2)
print(array1 - array2)
print(array1 / array2)
print(array1 ** array2)
print()

#Comparrison operators
scores = np.array([95,66,25,43,100,21])
print(scores >= 60)
print()

scores[scores < 60] = 0
print(scores)