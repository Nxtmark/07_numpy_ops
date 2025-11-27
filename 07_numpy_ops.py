import numpy as np
a = np.linspace(0,1,5)
b = np.random.rand(5,3)
print(a)
print(b.mean(axis=0))