import matplotlib.pyplot as plt
import numpy as np

x = np.array([2023, 2024, 2025, 2026])
y1 = np.array([15, 25, 30, 20])
y2 = np.array([46, 33, 85, 10])

plt.plot(x, y1, marker=".",  # Add a point to the coordinate point
                markersize=30,  # Size of the marker
                markerfacecolor="red",  # color of the marker
                markeredgecolor="black",  # color of the marker boarder
                linestyle="solid",  # style of the connecting lines
                linewidth=4,        # width of the line
                color="green")      # color of the line

# Use dictionary with the customized values
line_style = dict( marker=".",  
                markersize=30,  
                markerfacecolor="red", 
                markeredgecolor="black",
                linestyle="solid",  
                linewidth=4,        
                color="green")

plt.plot(x, y2, **line_style)    # use ** to call the dictionary
plt.show()

# This is like css. we can use inline attributes like in css