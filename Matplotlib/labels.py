import matplotlib.pyplot as plt
import numpy as np

x = np.array([2023, 2024, 2025, 2026])
y1 = np.array([15, 25, 30, 20])
y2 = np.array([46, 33, 85, 10])
y3 = np.array([51, 73, 22, 36])

plt.title("Class size", fontsize=20,
                        family="Arial",
                        fontweight="bold",
                        color="cyan")

plt.xlabel("Year", fontsize=20,
                    family="Arial",
                    fontweight="bold",
                    color="brown")

plt.ylabel("Student",fontsize=20,
                    family="Arial",
                    fontweight="bold",
                    color="brown")

# Customize the parameters in the x and y axes
plt.tick_params(axis="both",
                colors="red")

plt.plot(x, y1)
plt.plot(x, y2)
plt.plot(x, y3)

# Use to add the x coordinates at the ticks of the x axis
plt.xticks(x)

plt.show()