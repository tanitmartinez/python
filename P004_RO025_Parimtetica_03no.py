#P004_RO025_Parimtetica_03.py

#an = 459 (l'últim)
#n = 17 
#d = 84 (el que treus o afegeixes al num anterior)
#a1 = ?

#a1 = int(input("valor d'a1 = "))
an = int(input("valor de an = "))
n = int(input("valor de n = "))
d = int(input("valor de d = "))
a1 = an - (n - 1) * d #a17 = a1 - 16d

while n <= 17:
    a1 = an - (n - 1) * d
    n = n + 1
    print (n-1, "= ", round(an,2), end = " ")
    
#problema: no calcula bé
    
    