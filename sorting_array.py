import numpy as np

# shorting array

#a = np.floor(np.random.randn(1,6)*10)
#print(a)

#print('nilai max dari a =', a.max())
#print('posisi nilai max dari a =', a.argmax()) # untuk mencari posisi nilai di array a
#print('nilai min dari a =', a.min())
#print('posisi nilai min dari a =', a.argmin())

#print('mengurutkan array a =')
#print(np.short(a))

# shorting multiarray/array custom

dtipe = [('nama','S10'),('tinggi',int)]
data = [
    ('ucup',170),
    ('otong',150),
    ('mario',180)
]

a = np.array(data,dtype = dtipe)
print(a)

# mengurutkan berdasarkan tingi
print(np.sort(a, order = 'tinggi'))
# mengurutkan berdasarkan nama
print(np.sort(a, order = 'nama'))