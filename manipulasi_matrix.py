import numpy as np

a = np.array(([1,2,3],
              [4,5,6]))
# untuk melihat ukuran matrix
print('ukuran matrix a =', a.shape)
print(a)

# transpose matrix (baris dijadikan kolom, kolom dijadikan baris)
print('transpose dari matrix a =')
print(a.transpose()) # cara 1
print(np.transpose(a)) # cara 2

# flatten array (membuat semua matrix a menjadi 1 baris
print('flatten matrix a =')
print(a.ravel())

# reshape matrix
print('reshape matrix a =')
print(a.reshape(3,2)) # yang tadinya matrix a 2 baris dan 3 kolom di rubah menjadi 3 baris dan 2 kolom
