import numpy as np

# membuat matrix dengan tipe data tertentu
a = np.array(([1,2,3],[4,5,6]), dtype = int)

# membuat array dengan function
def kuadrat(baris,kolom):
    return kolom**2
b = np.fromfunction(kuadrat,(1,10),dtype = int)

# membuat matrix dengan function
def jumlah(baris,kolom):
    return (baris+kolom)
c = np.fromfunction(jumlah,(4,4),dtype = float)

print(c)


