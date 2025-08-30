import numpy as np, matplotlib.pyplot as plt

x = np.linspace(-3,3,500)
y = np.linspace(-3,3,500)
X, Y = np.meshgrid(x,y)
Z = np.sin(X**2+Y**2)*np.cos(5*X)*np.sin(5*Y)
plt.imshow(Z, cmap="hsv")
plt.axis("off")
plt.show()