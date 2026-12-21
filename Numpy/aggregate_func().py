import numpy as np

# Aggregate functions = summarize data and typically return a single value

array = np.array([[1,2,3,4,5],
                  [6,7,8,9,10]])

print(np.sum(array))
print(np.mean(array))
print(np.std(array))
print(np.min(array))
print(np.argmax(array)) #Print the index of the maximum value

print(np.sum(array, axis=0)) #Take the sum of all the columns
print(np.sum(array, axis=1)) #Take the sum of all the rows