#P004_RO025_Parimtetica_03.py
#exercici 15
"""
comentaris llargs posant 3 cometes a dalt i a baix

"""


a1 = -203
an = 902.5 #terme enèssim
d = 16.5

n = ((an - a1) / d) + 1
print ("n = ", n)
print () #deixa una linea en blanc despres de lo escrit anteriorment per seguir escribint el resultat.

k = n #guarda el 68 en la variable k per per tornar a tenir la n lliure

n = 1
s = 0
print ("n		a		s		\n") #/n per deixar una linea en bland despres (com print())

while n < k+1:
    a = a1 + (n - 1) * d
    s = a + s
    print(n, "		",a,"		",		s)
    #print (s, end = " ")
    n = n + 1