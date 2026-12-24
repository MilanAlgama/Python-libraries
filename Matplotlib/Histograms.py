import matplotlib.pyplot as plt
import numpy as np

# Histogram = A visual representation of the distribution of quantitative data.
#             They group values into bins (intervals)
#             and counts how many fall in each range.

scores = np.random.normal(loc=80, scale=10, size=100) # loc is the median for the random numbers
                                                      # scale is the distribution from the median    
scores = np.clip(scores, 0, 100) # Setting the boundaries

plt.hist(scores, bins=10, # bins = no of columns
                 color="lightgreen",
                 edgecolor="black")

plt.title("Exam Scores")
plt.xlabel("Scores")
plt.ylabel("No. of students")
plt.show()