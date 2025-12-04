#P008_RO038_for_n_imparells.py
#verificar la suma dels primers n imparells és igual a:

from math import *

n = int(input("número d'imparells = "))
suma = 0

for i in range (1, n+1):
    k = (2 * i) - 1
    suma = suma + k
print ("suma = ", suma)
if suma == pow (n,2): #pow = elevar
    print("verdader")
else:
    print ("fals")