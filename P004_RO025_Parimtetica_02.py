#P004_RO025_Parimtetica_02.py

#a1 = 12
#n = 1
#d = 5

a1 = int(input("valor d'a1 = "))
n = int(input("valor de n = "))
d = int(input("valor de d = "))

while n <= 32:
    an = a1 + (n-1) * d
    print ( round(an,2), end = " ")
    n = n + 1
