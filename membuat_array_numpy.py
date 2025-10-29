import numpy as np

#membuat vector
a = np.array([1,2,3,4,5])
b = np.array([1.5,3.2,5])

#membuat vector dengan range
c = np.arange(1,10,2) #menampilkan angka 1 - 10 dengan jarak 2

#membuat linspace
d = np.linspace(1,10,4)

#membuat array multidimensi / matrix
e = np.array([ (1,2,3), (4,5,6) ])

#membuat matrix dengan nilai nol
f = np.zeros((5,5))

#membuat matrix dengan nilai satu
g = np.ones((5,5))

#membuat matrix identitas ada dua cara
h1 = np.identity(5)
h2 = np.eye(5)

#display
print(h2)