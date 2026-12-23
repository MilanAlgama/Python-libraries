import matplotlib.pyplot as plt
import numpy as np

# Scatter graph = shows the relationship between two variables
#                 Helps to identify a corelation (+, -, none)
#                 Example: Study hours vs. Test scores

x1 = np.array([0,1,1,2,3,4,5,6,7,7,8])
y1 = np.array([55,60,65,62,68,70,75,78,82,85,87])

x2 = np.array([0,1,1,2,3,4,5,6,6,7,8,])
y2 = np.array([40,60,55,65,70,77,80,83,89,79,65])

plt.scatter(x1, y1, color="skyblue",
                    alpha = 0.5,
                    s = 100, # size of a point
                    label="Class A")

plt.scatter(x2, y2, color="red",
                    alpha = 0.5,
                    s = 100,
                     label="Class A")

plt.title("Test Scores")
plt.xlabel("Hours Studied")
plt.ylabel("Grade")

plt.legend() # Display the legendary of the data type
plt.show()