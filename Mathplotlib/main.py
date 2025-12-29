import matplotlib.pyplot as plt
import numpy as np
x = np.array([2022,2023,2024,2025])
y1= np.array([16,1000,18,19])
y2= np.array([23,134,29,100])

line_style = dict(marker="*",
         markersize=10,
         mfc="Red",
         linestyle="solid",
         linewidth=4)

plt.plot(x,y1,color ="#38FF01",**line_style)
plt.plot(x,y2,color ="#FF0000",**line_style)
plt.show()