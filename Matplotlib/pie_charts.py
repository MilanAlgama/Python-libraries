import matplotlib.pyplot as plt
import numpy as np

# Pie chart = circular chart divided into slices to show percentages of the total.
#             Good for visualizing distribution among categories.

categories = ["Freshmen", "Sophomores", "Juniors", "Seniors"]
values = np.array([300, 250, 275, 225])
colors = ["red", "yellow", "blue", "green"]

plt.pie(values, labels=categories,
                autopct="%1.1f%%",  
                colors=colors,
                explode=[0,0,0,0.2],
                shadow=True,
                startangle=90)  
                        
plt.title("CMU")
plt.show()

# explode mean the seperation between slices
# autopct mean auto percentage
# %1f = show with the decimal values
# %1.1f = Show only one decimal after integer
# %1.1f%% = show the percentage mark on the chart