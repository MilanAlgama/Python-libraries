import numpy as np

rng = np.random.default_rng() # use seed=1 to keep 1st and last eements as same as the 1st time comes

print(rng.integers(low=1, high=100))

print(rng.integers(low=1, high=100, size=3)) #print numbers in 1x3 array
print(rng.integers(low=1, high=100, size=(3, 2))) #print 2-D array between the given numbers

print(np.random.uniform()) # uniform values has getting equal change to pck and by defaults it shows the floating number between 0 and 1
print(np.random.uniform(low=-1, high=1)) #This gives the floating values between -1 and 1
print(np.random.uniform(low=-1, high=1, size=(3, 2))) #Crete 3x2 array

array = np.array([1,2,3,4,5])
rng.shuffle(array) # Shuffle the array 
print(array)

print(rng.choice(array)) # Choose a random choice number from the array