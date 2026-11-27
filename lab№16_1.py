import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-3, 7, 100)
y = np.exp(0.3 * x + 4)

plt.plot(x, y, 'k.-')

plt.xlabel('x')
plt.ylabel('y')
plt.title('Графік функції y = e^(0.3x + 4)')
plt.grid(True)

plt.savefig('result.tiff')
plt.show()
