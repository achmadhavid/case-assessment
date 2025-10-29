import numpy as np

a = np.arange(10)**2
print(a)

# indexing (mengambil nilai)
print('elemen ke 1 dari a =', a[0])
print('elemen ke 7 dari a =', a[6])
print('elemen ke terakhir dari a =', a[-1])

# slicing
print('elemen dari 1-6 =', a[0:6]) #[start:end]
print('elemen dari 4-akhir =', a[4:]) #[start:'kososngi saja']
print('elemen dari awal - 5 =', a[:5])

# iterasi
for i in a:
    print('value =', i)