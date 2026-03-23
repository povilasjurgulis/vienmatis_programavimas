import matplotlib.pyplot as plt
import numpy as np

x = np.array([2023, 2024, 2025, 2026])
y = np.array([15, 25, 30, 20])
y2 = np.array([20, 10, 25, 30])

plt.plot(x, y, marker = "o",
         markersize = 10,
         markerfacecolor = "green")

plt.plot(x, y2)

plt.show() # kad būtų pavaizduotas chart