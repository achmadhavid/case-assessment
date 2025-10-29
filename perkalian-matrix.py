import numpy as np

a = np.array(([1,2],
              [3,4]))
b = np.ones([2,2])

# perkalian matrix
c1 = np.dot(a,b)
c2 = a.dot(b)

print('hasil =', c1)
print('hasil =', c2)